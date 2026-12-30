"""Every number in the paper that comes from the scores, worked out from the two models' levels.

    python3 findings.py

Reads appendix C and writes paper/findings.json. It changes no scores. A share is a percentage of the work in the average
task unless its name says otherwise.
"""
import collections
import itertools
import json
import re
import statistics as st

from core import KEEP, MODELS, PAPER, SCORES, STEPS, YEARS, as_given, average, correlation, employment, is_counted, kappa, levels, read, widths

rows = [r for r in read(SCORES / "scores.csv") if is_counted(r)]
R = {"tasks": len(rows), "jobs": len({r["onet_soc"] for r in rows})}
one = {(m, y, r["id"]): widths(levels(r, m, y)) for r in rows for m in MODELS for y in YEARS}
B = {y: {r["id"]: average(r, y) for r in rows} for y in YEARS}
take = {y: {u: b[-1] for u, b in B[y].items()} for y in YEARS}
by_job, name = collections.defaultdict(list), {}
for r in rows:
    by_job[r["onet_soc"]].append(r)
    name[r["onet_soc"]] = r["occupation"]


def mean_take(y, rs):
    return st.mean(take[y][r["id"]] for r in rs)


# What machines take, and what each step keeps
for y in YEARS:
    t = list(take[y].values())
    b = [st.mean(B[y][r["id"]][i] for r in rows) for i in range(6)]
    kept = {k: b[i] - b[i + 1] for i, k in enumerate(STEPS)}
    alone = {k: sum(100 - average(r, y, off=[s for s in STEPS if s != k])[-1] for r in rows) / len(rows) for k in STEPS}
    R[y] = {
        "machines_take": round(b[-1], 2), "fable": round(st.mean(one["fable", y, r["id"]][-1] for r in rows), 2), "astra": round(st.mean(one["astra", y, r["id"]][-1] for r in rows), 2),
        "band": [round(x, 2) for x in b], "kept_by_step": {k: round(v, 2) for k, v in kept.items()},
        "share_of_what_people_keep_by_step": {k: round(100 * v / (100 - b[-1]), 1) for k, v in kept.items()},
        "each_step_alone_would_keep": {k: round(v, 2) for k, v in alone.items()},
        "pct_of_tasks": {
            "wholly_to_machines": round(100 * st.mean(x >= 99.999 for x in t), 1), "at_least_95_to_machines": round(100 * st.mean(x >= 95 for x in t), 1),
            "over_three_quarters_to_machines": round(100 * st.mean(x > 75 for x in t), 1), "quarter_to_three_quarters": round(100 * st.mean(25 <= x <= 75 for x in t), 1),
            "under_a_quarter_to_machines": round(100 * st.mean(x < 25 for x in t), 1), "none_to_machines": round(100 * st.mean(x <= 0.001 for x in t), 1),
            "people_keep_half_or_more": round(100 * st.mean(x <= 50 for x in t), 1), "people_keep_a_quarter_or_more": round(100 * st.mean(x <= 75 for x in t), 1)}}
    J = {s: mean_take(y, rs) for s, rs in by_job.items()}
    R[y]["jobs"] = {
        "each_job_once": round(st.mean(J.values()), 2), "people_keep_half_or_more": sum(v <= 50 for v in J.values()), "people_keep_a_quarter_or_more": sum(v <= 75 for v in J.values()),
        "machines_take_all_of": sum(v >= 99.999 for v in J.values()), "machines_take_95_or_more_of": sum(v >= 95 for v in J.values()),
        "most_kept": [[name[s], round(100 - J[s], 1), len(by_job[s])] for s in sorted(J, key=J.get)[:25]],
        "least_kept": [[name[s], round(100 - J[s], 1), len(by_job[s])] for s in sorted(J, key=J.get, reverse=True)[:12]]}
    lost, cum, half = sorted((100 - x for x in t), reverse=True), 0, None
    for i, x in enumerate(lost, 1):
        cum += x
        if half is None and cum >= sum(lost) / 2:
            half = i
    R[y]["half_of_what_people_keep_is_in_this_pct_of_tasks"] = round(100 * half / len(t), 1)


# What other values for the levels would give, and what each assumption is worth
def both_moved(r, y, step, by):
    """The average share if every level above none at one step were one level lower (by = -1) or higher (by = 1)."""
    total = 0
    for m in MODELS:
        v = levels(r, m, y)
        v[step] = max(0, min(4, v[step] + by)) if v[step] else 0
        total += widths(v)[-1] / 2
    return total


sens = {}
for label, keep in {"0, .10, .50, .90, 1": [0, .1, .5, .9, 1], "0, .25, .50, .75, 1": [0, .25, .5, .75, 1], "0, .05, .25, .75, 1 (low end of each band)": [0, .05, .25, .75, 1], "0, .25, .75, .95, 1 (high end of each band)": [0, .25, .75, .95, 1]}.items():
    sens[f"values {label}"] = {y: round(st.mean(average(r, y, keep)[-1] for r in rows), 1) for y in YEARS}
for z in (.01, .025, .05):                                    # none is counted as 0, although its band runs up to about a twentieth
    sens[f"each score of none counted as {100 * z:g}% kept"] = {y: round(st.mean(average(r, y, [z] + KEEP[1:])[-1] for r in rows), 1) for y in YEARS}
for k in STEPS:
    sens[f"{k} set to none"] = {y: round(st.mean(average(r, y, off=(k,))[-1] for r in rows), 1) for y in YEARS}
for pair in (("gap", "friction"), ("friction", "price")):
    sens[f"{pair[0]} and {pair[1]} set to none"] = {y: round(st.mean(average(r, y, off=pair)[-1] for r in rows), 1) for y in YEARS}
for k in ("gap", "friction"):
    sens[f"{k} one level lower wherever above none"] = {y: round(st.mean(both_moved(r, y, k, -1) for r in rows), 1) for y in YEARS}
    sens[f"{k} one level higher wherever above none"] = {y: round(st.mean(both_moved(r, y, k, 1) for r in rows), 1) for y in YEARS}
sens["each job counted once"] = {y: R[y]["jobs"]["each_job_once"] for y in YEARS}
staff = {s: n for s, n in employment(by_job).items() if n}     # US employees, for the jobs that the survey covers
sens["each job weighted by its employment"] = {y: round(sum(n * mean_take(y, by_job[s]) for s, n in staff.items()) / sum(staff.values()), 1) for y in YEARS}
R["employment"] = {"jobs with a figure": len(staff), "employees in them": round(sum(staff.values()))}

# Tasks weighted by O*NET's own ratings of them, where it has all three
rated = [(r, float(r["importance"]), float(r["relevance"]) / 100, float(r["times_a_year"])) for r in rows if r["importance"] and r["relevance"] and r["times_a_year"]]
R["tasks_with_onet_ratings"] = len(rated)
for label, weight in {"importance": lambda i, v, f: i, "importance times relevance": lambda i, v, f: i * v, "frequency": lambda i, v, f: f * v}.items():
    sens[f"tasks weighted by O*NET's {label}, each job counted once"] = {}
    for y in YEARS:
        g = collections.defaultdict(list)
        for r, *q in rated:
            g[r["onet_soc"]].append((weight(*q), take[y][r["id"]]))
        sens[f"tasks weighted by O*NET's {label}, each job counted once"][y] = round(st.mean(sum(w * x for w, x in v) / sum(w for w, x in v) for v in g.values()), 1)
R["sensitivity: machines take"] = sens


# Does the first date tell us about the second?
def ranks(v):
    order, k, i = sorted(v, key=v.get), {}, 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and abs(v[order[j + 1]] - v[order[i]]) < 1e-9:
            j += 1
        for q in order[i:j + 1]:
            k[q] = (i + j) / 2
        i = j + 1
    return k


def spearman(a, b):
    ra, rb = ranks(a), ranks(b)
    return round(correlation([ra[k] for k in ra], [rb[k] for k in ra]), 2)


G = collections.defaultdict(list)
for r in rows:
    G[r["onet_soc"][:2]].append(r)
R["order at the two dates, rank correlation"] = {
    "tasks": spearman(take["2035"], take["2045"]), "jobs": spearman({s: mean_take("2035", v) for s, v in by_job.items()}, {s: mean_take("2045", v) for s, v in by_job.items()}),
    "occupation groups": spearman({s: mean_take("2035", v) for s, v in G.items()}, {s: mean_take("2045", v) for s, v in G.items()})}
R["groups"] = {s: {"tasks": len(v), **{y: round(mean_take(y, v), 1) for y in YEARS}, "gap_2035": round(st.mean(B["2035"][r["id"]][1] - B["2035"][r["id"]][2] for r in v), 1), "friction_2035": round(st.mean(B["2035"][r["id"]][3] - B["2035"][r["id"]][4] for r in v), 1)} for s, v in sorted(G.items())}

# The kinds of work in which what people keep lies. Two models sorted every task, and each sort counts for half.
SHORT = {"Playing sport and games": "sport", "Performing and directing concerts, theater, and other live shows": "performing", "Leading worship and ceremonies (weddings, funerals)": "worship",
         "Making art and craft of one's own": "art", "Raising the young, teaching, and coaching": "young", "Caring for the old, the sick, and the troubled": "caring", "Governing, justice, and community": "governing",
         "Other named kinds of work": "other named kinds", "None of the named kinds": "none of the 32 kinds"}
kinds = {k["code"]: k for k in read(SCORES / "kinds-of-work.csv")}
sort = {q["id"]: (q["sort_1"], q["sort_2"]) for q in read(SCORES / "kinds-by-task.csv")}
SEVEN = list(SHORT.values())[:7]
for y in YEARS:
    total = sum(100 - x for x in take[y].values())
    share, count, keep_kind = collections.Counter(), collections.Counter(), collections.Counter()
    for r in rows:
        for c in sort[r["id"]]:
            role = SHORT[kinds[c]["role"]]
            share[role] += (100 - take[y][r["id"]]) / 2
            count[role] += 0.5
            keep_kind[c] += (100 - take[y][r["id"]]) / 2
    R[y]["where_what_people_keep_lies"] = {k: {"pct_of_all_kept": round(100 * v / total, 1), "pct_of_tasks": round(100 * count[k] / len(rows), 1), "people_keep_pct_of_it": round(v / count[k], 1)} for k, v in share.most_common()}
    seven = [k for k in share if k in SEVEN]
    R[y]["seven_roles"] = {"pct_of_all_kept": round(100 * sum(share[k] for k in seven) / total, 1), "pct_of_tasks": round(100 * sum(count[k] for k in seven) / len(rows), 1)}
    R[y]["largest_other_kinds"] = [[kinds[c]["kind"], round(100 * v / total, 1)] for c, v in keep_kind.most_common(40) if SHORT[kinds[c]["role"]] not in SEVEN][:8]

# How far the two models agree
gap = {y: [abs(one["fable", y, r["id"]][-1] - one["astra", y, r["id"]][-1]) for r in rows] for y in YEARS}
shares = {(m, y): [one[m, y, r["id"]][-1] for r in rows] for m in MODELS for y in YEARS}
job_shares = {(m, y): [st.mean(one[m, y, r["id"]][-1] for r in v) for v in by_job.values()] for m in MODELS for y in YEARS}
R["agreement"] = {y: {"same_share_pct": round(100 * st.mean(x < 0.01 for x in gap[y]), 1), "30_or_more_apart": sum(x >= 30 - 1e-6 for x in gap[y]), "30_or_more_apart_pct": round(100 * st.mean(x >= 30 - 1e-6 for x in gap[y]), 1),
                      "within_15_pct": round(100 * st.mean(x <= 15.0001 for x in gap[y]), 1), "mean_points_apart": round(st.mean(gap[y]), 1),
                      "correlation_of_shares": round(correlation(shares["fable", y], shares["astra", y]), 3), "correlation_by_job": round(correlation(job_shares["fable", y], job_shares["astra", y]), 3)} for y in YEARS}

# What the two large fences of 2035 consist of. The models named the kind of friction. For the gap, their reasons are searched
# for whole words that point to physical work or to people and workplaces, which is approximate.
HANDS = re.compile(r"\b(robots?|robotic|physical(ly)?|hands?|handling|hand-\w+|manipulat\w*|dexter\w*|bod(y|ies)|bodily|on-?site|installing|installation|repairs?|repairing|assembl(y|ing|e)|lift(s|ing)?|climb(s|ing)?|carry(ing)?"
                   r"|touch|instruments?|equipment|tools?|clean(s|ing)?|cook(s|ing)?|cut(s|ting)?|surg(ery|ical|eon|eons)|specimens?|terrain|unstructured|premises|vehicles?|animals?|weld(s|ing)?|paint(s|ing)?|grasp\w*|irregular\w*"
                   r"|confined|machinery|buildings?|homes?|fields?|outdoors?|sites?)\b", re.I)
PEOPLE = re.compile(r"\b(counterparts?|negotiat\w*|relationships?|contacts?|experience (of|in|with|built)|workplaces?|local knowledge|tacit|undocumented|institutional|share (more|information|with)|agree\w*|persuad\w*|cooperat\w*"
                    r"|rapport|colleagues?|informal\w*|history|histories)\b", re.I)
why = {(q["model"], q["id"]): q["gap_why"] for q in read(SCORES / "replies-2035.csv")}
R["friction in 2035 by the kind the model gave, pct"], R["gap in 2035 by the words of the reason, pct"] = {}, {}
for m in MODELS:
    kind, words = collections.Counter(), collections.Counter()
    for r in rows:
        w = one[m, "2035", r["id"]]
        if w[3] - w[4]:
            kind[r[f"{m}_2035_friction_kind"] or "not given"] += w[3] - w[4]
        if w[1] - w[2]:
            hands, people = bool(HANDS.search(why[m, r["id"]])), bool(PEOPLE.search(why[m, r["id"]]))
            words["physical" if hands and not people else "learning or counterparts" if people and not hands else "both or neither"] += w[1] - w[2]
    R["friction in 2035 by the kind the model gave, pct"][m] = {k: round(100 * v / sum(kind.values()), 1) for k, v in kind.most_common()}
    R["gap in 2035 by the words of the reason, pct"][m] = {k: round(100 * v / sum(words.values()), 1) for k, v in words.most_common()}
where = collections.Counter()
for r in rows:
    where[r["onet_soc"][:2]] += B["2045"][r["id"]][3] - B["2045"][r["id"]][4]
R["friction in 2045, pct in"] = {"health care": round(100 * (where["29"] + where["31"]) / sum(where.values()), 1), "education": round(100 * where["25"] / sum(where.values()), 1)}

# The shares for 2045 if the levels are used exactly as the models gave them (Appendix B)
before = {m: [widths(as_given(r, m, "2045"))[-1] for r in rows] for m in MODELS}
R["machines take in 2045 before the rule on inertia"] = {m: round(st.mean(before[m]), 2) for m in MODELS}
R["machines take in 2045 before the rule on inertia"]["both"] = round(st.mean((a + b) / 2 for a, b in zip(*before.values())), 2)

pairs = {(y, k): [(levels(r, "fable", y)[k], levels(r, "astra", y)[k]) for r in rows] for y in YEARS for k in STEPS}
for label, power in (("kappa", 2), ("kappa with linear weights", 1)):
    R[label] = {y: {k: None if kappa(pairs[y, k], power) is None else round(kappa(pairs[y, k], power), 3) for k in STEPS} for y in YEARS}
R["tasks with trust above none in 2045"] = {"by both models": sum(a > 0 and b > 0 for a, b in pairs["2045", "trust"]), "by either model": sum(a > 0 or b > 0 for a, b in pairs["2045", "trust"])}
R["the two models name the same kind of buyer, pct of tasks"] = {}
for y in YEARS:
    buyer = {(q["model"], q["id"]): q["buyer_kind"] for q in read(SCORES / f"replies-{y}.csv")}
    R["the two models name the same kind of buyer, pct of tasks"][y] = round(100 * st.mean(buyer["fable", r["id"]] == buyer["astra", r["id"]] for r in rows), 1)

# The part of what people keep that a step accounts for depends on which steps come before it. The levels were given for one order.
# This works out the parts for all 120 orders of the five steps with the same levels.
R["share of what people keep by step, over all orders of the steps, lowest and highest"] = {}
for y in YEARS:
    seen = collections.Counter(tuple(levels(r, m, y).values()) for r in rows for m in MODELS)
    parts = []
    for order in itertools.permutations(range(5)):
        held = [0.0] * 5
        for v, n in seen.items():
            left = n
            for i in order:
                held[i] += left * KEEP[v[i]]
                left *= 1 - KEEP[v[i]]
        parts.append([100 * h / sum(held) for h in held])
    ends = {k: [p[i] for p in parts] for i, k in enumerate(STEPS)}
    ends["gap and friction together"] = [p[1] + p[3] for p in parts]
    R["share of what people keep by step, over all orders of the steps, lowest and highest"][y] = {k: [round(min(v), 1), round(max(v), 1)] for k, v in ends.items()}
(PAPER / "findings.json").write_text(json.dumps(R, indent=1, ensure_ascii=False), encoding="utf-8")
if __name__ == "__main__":
    print(f"{R['tasks']:,} tasks in {R['jobs']} occupations. Machines take {R['2035']['machines_take']}% in 2035 and {R['2045']['machines_take']}% in 2045.")
    print("All the figures are in paper/findings.json.")
