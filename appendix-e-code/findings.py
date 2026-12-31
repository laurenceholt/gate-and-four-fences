"""Every number in the paper that comes from the scores, worked out from the two models' levels.

    python3 findings.py

Reads appendix C and writes paper/findings.json. It changes no scores. A share is a percentage of the work in the average
task unless its name says otherwise. Figures keep four decimal places, so that each is rounded once, where it is printed.
"""
import collections
import itertools
import json
import re
import statistics as st

from core import KEEP, MODELS, PAPER, SCORES, STEPS, YEARS, average, correlation, employment, is_counted, kappa, levels, read, widths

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
        "machines_take": round(b[-1], 4), "fable": round(st.mean(one["fable", y, r["id"]][-1] for r in rows), 4), "astra": round(st.mean(one["astra", y, r["id"]][-1] for r in rows), 4),
        "band": [round(x, 4) for x in b], "kept_by_step": {k: round(v, 4) for k, v in kept.items()},
        "share_of_what_people_keep_by_step": {k: round(100 * v / (100 - b[-1]), 4) for k, v in kept.items()},
        "each_step_alone_would_keep": {k: round(v, 4) for k, v in alone.items()},
        "pct_of_tasks": {
            "wholly_to_machines": round(100 * st.mean(x >= 99.999 for x in t), 4), "at_least_95_to_machines": round(100 * st.mean(x >= 95 for x in t), 4),
            "over_three_quarters_to_machines": round(100 * st.mean(x > 75 for x in t), 4), "quarter_to_three_quarters": round(100 * st.mean(25 <= x <= 75 for x in t), 4),
            "under_a_quarter_to_machines": round(100 * st.mean(x < 25 for x in t), 4), "none_to_machines": round(100 * st.mean(x <= 0.001 for x in t), 4),
            "people_keep_half_or_more": round(100 * st.mean(x <= 50 for x in t), 4), "people_keep_a_quarter_or_more": round(100 * st.mean(x <= 75 for x in t), 4)}}
    J = {s: mean_take(y, rs) for s, rs in by_job.items()}
    R[y]["jobs"] = {
        "each_job_once": round(st.mean(J.values()), 4), "people_keep_half_or_more": sum(v <= 50 for v in J.values()), "people_keep_a_quarter_or_more": sum(v <= 75 for v in J.values()),
        "machines_take_all_of": sum(v >= 99.999 for v in J.values()), "machines_take_95_or_more_of": sum(v >= 95 for v in J.values()),
        "most_kept": [[name[s], round(100 - J[s], 4), len(by_job[s])] for s in sorted(J, key=J.get)[:25]],
        "least_kept": [[name[s], round(100 - J[s], 4), len(by_job[s])] for s in sorted(J, key=J.get, reverse=True)[:12]]}
    lost, cum, half = sorted((100 - x for x in t), reverse=True), 0, None
    for i, x in enumerate(lost, 1):
        cum += x
        if half is None and cum >= sum(lost) / 2:
            half = i
    R[y]["half_of_what_people_keep_is_in_this_pct_of_tasks"] = round(100 * half / len(t), 4)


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
    sens[f"values {label}"] = {y: round(st.mean(average(r, y, keep)[-1] for r in rows), 4) for y in YEARS}
for z in (.01, .025, .05):                                    # none is counted as 0, although its band runs up to about a twentieth
    sens[f"each score of none counted as {100 * z:g}% kept"] = {y: round(st.mean(average(r, y, [z] + KEEP[1:])[-1] for r in rows), 4) for y in YEARS}
for k in STEPS:
    sens[f"{k} set to none"] = {y: round(st.mean(average(r, y, off=(k,))[-1] for r in rows), 4) for y in YEARS}
for pair in (("gap", "friction"), ("friction", "price")):
    sens[f"{pair[0]} and {pair[1]} set to none"] = {y: round(st.mean(average(r, y, off=pair)[-1] for r in rows), 4) for y in YEARS}
for k in ("gap", "friction"):
    sens[f"{k} one level lower wherever above none"] = {y: round(st.mean(both_moved(r, y, k, -1) for r in rows), 4) for y in YEARS}
    sens[f"{k} one level higher wherever above none"] = {y: round(st.mean(both_moved(r, y, k, 1) for r in rows), 4) for y in YEARS}


def two_slices(r, m, y):
    """The share if a rule and inertia, scored together as one small slice, kept two small slices, one after the other."""
    v = levels(r, m, y)
    return widths(v)[-1] * (1 - KEEP[1] if v["friction"] == 1 and r[f"{m}_{y}_friction_kind"] == "both" else 1)


sens["a rule and inertia together at a small slice keep two of them"] = {y: round(st.mean(two_slices(r, m, y) for r in rows for m in MODELS), 4) for y in YEARS}
sens["each job counted once"] = {y: R[y]["jobs"]["each_job_once"] for y in YEARS}
staff = {s: n for s, n in employment(by_job).items() if n}     # US employment, for the occupations that the survey covers
sens["each job weighted by its employment"] = {y: round(sum(n * mean_take(y, by_job[s]) for s, n in staff.items()) / sum(staff.values()), 4) for y in YEARS}
R["employment"] = {"occupations with a figure": len(staff), "jobs in them": round(sum(staff.values()))}

# Tasks weighted by O*NET's own ratings of them, where it has all three
rated = [(r, float(r["importance"]), float(r["relevance"]) / 100, float(r["times_a_year"])) for r in rows if r["importance"] and r["relevance"] and r["times_a_year"]]
R["tasks_with_onet_ratings"] = len(rated)
for label, weight in {"importance": lambda i, v, f: i, "importance times relevance": lambda i, v, f: i * v, "frequency times relevance": lambda i, v, f: f * v, "frequency": lambda i, v, f: f}.items():
    sens[f"tasks weighted by O*NET's {label}, each job counted once"] = {}
    for y in YEARS:
        g = collections.defaultdict(list)
        for r, *q in rated:
            g[r["onet_soc"]].append((weight(*q), take[y][r["id"]]))
        sens[f"tasks weighted by O*NET's {label}, each job counted once"][y] = round(st.mean(sum(w * x for w, x in v) / sum(w for w, x in v) for v in g.values()), 4)

# Tasks weighted by the time that they take, by two estimates of it (Appendix C). A task without an estimate is left out.
R["task times"] = {}
for label, column in {"Claude's estimate of its time": "time_share_claude", "an estimate of its time from O*NET's ratings": "time_share_onet"}.items():
    time = {q["id"]: float(q[column]) for q in read(SCORES / "task-times.csv") if q[column]}
    timed = {s: [r["id"] for r in rs if r["id"] in time] for s, rs in by_job.items()}
    J = {y: {s: sum(time[u] * take[y][u] for u in us) / sum(time[u] for u in us) for s, us in timed.items()} for y in YEARS}
    sens[f"each task weighted by {label}, each job counted once"] = {y: round(st.mean(J[y].values()), 4) for y in YEARS}
    sens[f"each task weighted by {label}, each job weighted by its employment"] = {y: round(sum(n * J[y][s] for s, n in staff.items()) / sum(staff.values()), 4) for y in YEARS}
    R["task times"][label] = {"tasks with an estimate": sum(map(len, timed.values())), "jobs with one for every task": sum(len(us) == len(by_job[s]) for s, us in timed.items()),
                              "average change in a job's share": {y: round(st.mean(abs(J[y][s] - mean_take(y, by_job[s])) for s in by_job), 4) for y in YEARS},
                              "machines take in 2035": {name[s]: round(J["2035"][s], 4) for s in ("37-2011.00", "41-2011.00", "43-4051.00")}}
R["sensitivity: machines take"] = sens

# With a step set to none in 2035, some tasks go further to machines than they do in 2045, when a rule or a buyer still keeps some of the work.
# How many do, and the average share if none of them could.
R["a step set to none in 2035: tasks that pass their share for 2045, and the average if none could"] = {}
for off in (("gap",), ("friction",), ("gap", "friction")):
    t = {r["id"]: average(r, "2035", off=off)[-1] for r in rows}
    R["a step set to none in 2035: tasks that pass their share for 2045, and the average if none could"][" and ".join(off)] = [
        sum(x > take["2045"][u] + 1e-6 for u, x in t.items()), round(st.mean(min(x, take["2045"][u]) for u, x in t.items()), 4)]

# Where a level in 2045 is out of the ordinary: friction above a small slice, and the capability gap above none
R["tasks in 2045 with friction above a small slice, by model"] = {m: [r["id"] for r in rows if levels(r, m, "2045")["friction"] > 1] for m in MODELS}
R["tasks in 2045 with the gap above none, by model"] = {m: [r["id"] for r in rows if levels(r, m, "2045")["gap"] > 0] for m in MODELS}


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
    return round(correlation([ra[k] for k in ra], [rb[k] for k in ra]), 4)


G = collections.defaultdict(list)
for r in rows:
    G[r["onet_soc"][:2]].append(r)
R["order at the two dates, rank correlation"] = {
    "tasks": spearman(take["2035"], take["2045"]), "jobs": spearman({s: mean_take("2035", v) for s, v in by_job.items()}, {s: mean_take("2045", v) for s, v in by_job.items()}),
    "occupation groups": spearman({s: mean_take("2035", v) for s, v in G.items()}, {s: mean_take("2045", v) for s, v in G.items()})}
R["groups"] = {s: {"tasks": len(v), **{y: round(mean_take(y, v), 4) for y in YEARS}, "gap_2035": round(st.mean(B["2035"][r["id"]][1] - B["2035"][r["id"]][2] for r in v), 4), "friction_2035": round(st.mean(B["2035"][r["id"]][3] - B["2035"][r["id"]][4] for r in v), 4)} for s, v in sorted(G.items())}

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
    R[y]["where_what_people_keep_lies"] = {k: {"pct_of_all_kept": round(100 * v / total, 4), "pct_of_tasks": round(100 * count[k] / len(rows), 4), "people_keep_pct_of_it": round(v / count[k], 4)} for k, v in share.most_common()}
    seven = [k for k in share if k in SEVEN]
    R[y]["seven_roles"] = {"pct_of_all_kept": round(100 * sum(share[k] for k in seven) / total, 4), "pct_of_tasks": round(100 * sum(count[k] for k in seven) / len(rows), 4)}
    R[y]["largest_other_kinds"] = [[kinds[c]["kind"], round(100 * v / total, 4)] for c, v in keep_kind.most_common(40) if SHORT[kinds[c]["role"]] not in SEVEN][:8]



# Do the seven roles still stand out if the work is counted in another way?
def by_role(kept, weight=None):
    """What people keep in the average task of each role in 2045, from what they keep in each task, and the seven roles' part of it all."""
    held, count = collections.Counter(), collections.Counter()
    for r in rows:
        w = weight[r["id"]] if weight else 1
        for c in sort[r["id"]]:
            role = SHORT[kinds[c]["role"]]
            for k in (role, "the seven roles" if role in SEVEN else "all other tasks"):
                held[k] += w * kept[r["id"]] / 2
                count[k] += w / 2
    return {**{k: round(held[k] / count[k], 4) for k in [*SHORT.values(), "the seven roles", "all other tasks"]},
            "the seven roles' part of what people keep": round(100 * held["the seven roles"] / (held["the seven roles"] + held["all other tasks"]), 4)}


keep45 = {u: 100 - x for u, x in take["2045"].items()}
R["what people keep in the average task in 2045"] = {
    **{f"none counted as {100 * z:g}%": by_role({r["id"]: 100 - average(r, "2045", [z] + KEEP[1:])[-1] for r in rows}) for z in (0, .01, .025, .05)},
    **{f"{m} alone": by_role({r["id"]: 100 - one[m, "2045", r["id"]][-1] for r in rows}) for m in MODELS},
    "each job counted once": by_role(keep45, {r["id"]: 1 / len(by_job[r["onet_soc"]]) for r in rows}),
    "each job weighted by its employment": by_role(keep45, {r["id"]: staff.get(r["onet_soc"], 0) / len(by_job[r["onet_soc"]]) for r in rows})}

# How far the two models agree
gap = {y: [abs(one["fable", y, r["id"]][-1] - one["astra", y, r["id"]][-1]) for r in rows] for y in YEARS}
shares = {(m, y): [one[m, y, r["id"]][-1] for r in rows] for m in MODELS for y in YEARS}
job_shares = {(m, y): [st.mean(one[m, y, r["id"]][-1] for r in v) for v in by_job.values()] for m in MODELS for y in YEARS}
R["agreement"] = {y: {"same_share_pct": round(100 * st.mean(x < 0.01 for x in gap[y]), 4), "30_or_more_apart": sum(x >= 30 - 1e-6 for x in gap[y]), "30_or_more_apart_pct": round(100 * st.mean(x >= 30 - 1e-6 for x in gap[y]), 4),
                      "within_15_pct": round(100 * st.mean(x <= 15.0001 for x in gap[y]), 4), "mean_points_apart": round(st.mean(gap[y]), 4),
                      "correlation_of_shares": round(correlation(shares["fable", y], shares["astra", y]), 4), "correlation_by_job": round(correlation(job_shares["fable", y], job_shares["astra", y]), 4)} for y in YEARS}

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
    R["friction in 2035 by the kind the model gave, pct"][m] = {k: round(100 * v / sum(kind.values()), 4) for k, v in kind.most_common()}
    R["gap in 2035 by the words of the reason, pct"][m] = {k: round(100 * v / sum(words.values()), 4) for k, v in words.most_common()}
where = collections.Counter()
for r in rows:
    where[r["onet_soc"][:2]] += B["2045"][r["id"]][3] - B["2045"][r["id"]][4]
R["friction in 2045, pct in"] = {"health care": round(100 * (where["29"] + where["31"]) / sum(where.values()), 4), "education": round(100 * where["25"] / sum(where.values()), 4)}

pairs = {(y, k): [(levels(r, "fable", y)[k], levels(r, "astra", y)[k]) for r in rows] for y in YEARS for k in STEPS}
for label, power in (("kappa", 2), ("kappa with linear weights", 1)):
    R[label] = {y: {k: None if kappa(pairs[y, k], power) is None else round(kappa(pairs[y, k], power), 4) for k in STEPS} for y in YEARS}
R["tasks with trust above none in 2045"] = {"by both models": sum(a > 0 and b > 0 for a, b in pairs["2045", "trust"]), "by either model": sum(a > 0 or b > 0 for a, b in pairs["2045", "trust"])}
R["the two models name the same kind of buyer, pct of tasks"] = {}
for y in YEARS:
    buyer = {(q["model"], q["id"]): q["buyer_kind"] for q in read(SCORES / f"replies-{y}.csv")}
    R["the two models name the same kind of buyer, pct of tasks"][y] = round(100 * st.mean(buyer["fable", r["id"]] == buyer["astra", r["id"]] for r in rows), 4)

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
    R["share of what people keep by step, over all orders of the steps, lowest and highest"][y] = {k: [round(min(v), 4), round(max(v), 4)] for k, v in ends.items()}
(PAPER / "findings.json").write_text(json.dumps(R, indent=1, ensure_ascii=False), encoding="utf-8")
if __name__ == "__main__":
    print(f"{R['tasks']:,} tasks in {R['jobs']} occupations. Machines take {R['2035']['machines_take']:.1f}% in 2035 and {R['2045']['machines_take']:.1f}% in 2045.")
    print("All the figures are in paper/findings.json.")
