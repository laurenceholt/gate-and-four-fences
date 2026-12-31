"""The figures of Appendix D: the seven test runs, the first full scoring, how far the models agreed, and the author's own readings.

    python3 tests_and_reviews.py

Reads the test scores and the first full scoring in appendix D and the final scores in appendix C. Writes test-runs.csv and agreement.csv in appendix D, and
prints the summary of the author's readings. Every share is worked out with the final values of the levels (0, 15, 50, 85, and
100%). The first two runs were made with 45% for "about half".
"""
import collections
import statistics as st

from core import KEEP, SCORES, STEPS, TESTS, YEARS, is_counted, kappa, levels, read, widths, write

NAMES = {"claude-fable-5-2": "Claude Fable 5.2", "claude-opus-5-5": "Claude Opus 5.5", "gpt-6.3-astra": "GPT-6.3 Astra"}
scores = read(TESTS / "test-scores.csv")
S = collections.defaultdict(dict)                            # (run, model, year, scoring) -> id -> levels, or None if set aside as upkeep
for r in scores:
    S[r["run"], r["model"], r["year"], r["scoring"]][r["id"]] = None if r["upkeep"] == "1" else {k: int(r[k]) for k in STEPS}


def share(v):
    return widths(v)[-1]


def kept(vs):
    """What each step keeps for people, in percent of all the work."""
    w = [st.mean(widths(v)[i] for v in vs) for i in range(6)]
    return {f"kept_at_{k}": round(w[i] - w[i + 1], 1) for i, k in enumerate(STEPS)}


# 1. What each run gave. Where two models scored a run, only the tasks that both of them counted are averaged.
out = []
for (run, model, year, scoring), tasks in S.items():
    if scoring != "first":
        continue
    peers = [t for (a, b, c, d), t in S.items() if (a, c, d) == (run, year, "first")]
    use = [i for i in tasks if all(t.get(i) is not None for t in peers)]
    vs = [tasks[i] for i in use]
    out.append({"run": run, "model": NAMES[model], "year": year, "tasks_scored": len(tasks), "tasks_counted": len(use),
                "machines_take": round(st.mean(map(share, vs)), 1), **kept(vs)})
out.sort(key=lambda r: (r["run"], r["year"] == "2035", r["model"]))
write(TESTS / "test-runs.csv", out)
print("What machines take, by run")
for r in out:
    print(f"  run {r['run']}  {r['year']}  {r['model']:17s} {r['machines_take']:5.1f}% on {r['tasks_counted']} tasks")


# 2. How far two scorings of the same tasks agree
def compare(label, a, b, name_a, name_b, year):
    use = [i for i in a if a[i] is not None and b.get(i) is not None]
    x, y = [share(a[i]) for i in use], [share(b[i]) for i in use]
    k, linear = ({s: kappa([(a[i][s], b[i][s]) for i in use], power) for s in STEPS} for power in (2, 1))
    return {"scoring": label, "year": year, "first": name_a, "second": name_b, "tasks": len(use), "machines_take_first": round(st.mean(x), 1), "machines_take_second": round(st.mean(y), 1),
            "difference": round(st.mean(x) - st.mean(y), 1), "pct_of_tasks_30_or_more_points_apart": round(100 * st.mean(abs(p - q) >= 30 - 1e-6 for p, q in zip(x, y)), 1),
            **{f"same_level_at_{s}_pct": round(100 * st.mean(a[i][s] == b[i][s] for i in use), 1) for s in STEPS}, **{f"kappa_{s}": "" if k[s] is None else round(k[s], 2) for s in STEPS},
            **{f"linear_kappa_{s}": "" if linear[s] is None else round(linear[s], 2) for s in STEPS}}


pairs = []
for run in "1234567":
    for year in ("2045", "2035"):
        first = [(m, t) for (a, m, c, d), t in S.items() if (a, c, d) == (run, year, "first")]
        if len(first) == 2:
            (m1, a), (m2, b) = first
            pairs.append(compare(f"run {run}", a, b, NAMES[m1], NAMES[m2], year))
        for m, a in first:
            if (run, m, year, "second") in S:
                pairs.append(compare(f"run {run}", a, S[run, m, year, "second"], NAMES[m], NAMES[m] + ", again", year))
final = [r for r in read(SCORES / "scores.csv") if is_counted(r)]
first = [r for r in read(TESTS / "first-full-scoring.csv") if is_counted(r)]
F, A = "Claude Fable 5.2", "GPT-6.3 Astra"
full = {(when, m, y): {r["id"]: levels(r, m, y) for r in rs} for when, rs in (("first", first), ("final", final)) for m in ("fable", "astra") for y in YEARS}
for when, label in (("first", "first full scoring"), ("final", "final scoring")):
    pairs += [compare(label, full[when, "fable", y], full[when, "astra", y], F, A, y) for y in ("2045", "2035")]
pairs += [compare("first full scoring", full["first", m, y], full["final", m, y], name, name + ", final scoring", y) for m, name in (("fable", F), ("astra", A)) for y in ("2045", "2035")]
write(TESTS / "agreement.csv", pairs)
print("\nHow far two scorings agree (kappa with quadratic weights at the gate and the four fences)")
for p in pairs:
    print(f"  {p['scoring']:20s} {p['year']}  {p['first']:17s} | {p['second']:23s} {p['difference']:+5.1f} points, {p['pct_of_tasks_30_or_more_points_apart']:4.1f}% of tasks 30 or more apart, kappa", " ".join(f"{p[f'kappa_{s}']!s:>5s}" for s in STEPS))

# 3. The 80 tasks that the author scored by hand for 2045
hand = read(TESTS / "hand-scores.csv")
print("\nThe author's scores by hand, 2045")
for label, rs in (("first 50", [r for r in hand if r["round"] == "1"]), ("other 30", [r for r in hand if r["round"] == "2"]), ("all 80", hand)):
    m = {w: st.mean(share({k: int(r[f"{w}_{k}"]) for k in STEPS}) for r in rs) for w in ("author", "fable", "opus")}
    far = {w: st.mean(abs(share({k: int(r[f"{w}_{k}"]) for k in STEPS}) - share({k: int(r[f"author_{k}"]) for k in STEPS})) for r in rs) for w in ("fable", "opus")}
    print(f"  {label}: machines take {m['author']:.1f}% by the author, {m['fable']:.1f}% by Fable, {m['opus']:.1f}% by Opus; a task differs from the author's by {far['fable']:.1f} and {far['opus']:.1f} points on average")

# 4. The 40 tasks of which the author chose between two unlabeled readings, 2035
print("\nThe author's choices between two unlabeled readings, 2035")
for n in "12":
    rs = [r for r in read(TESTS / "blind-readings.csv") if r["reading"] == n]
    v = {m: [share({k: int(r[f"{m}_2035_{k}"]) for k in STEPS}) for r in rs] for m in ("fable", "astra")}
    chosen = [v[r["author_chose"]][i] for i, r in enumerate(rs)]
    other = [v["astra" if r["author_chose"] == "fable" else "fable"][i] for i, r in enumerate(rs)]
    print(f"  reading {n}: chose Fable's on {sum(r['author_chose'] == 'fable' for r in rs)} and Astra's on {sum(r['author_chose'] == 'astra' for r in rs)}; the reading that gives machines more on {sum(c > o for c, o in zip(chosen, other))}, less on {sum(c < o for c, o in zip(chosen, other))}, the same on {sum(c == o for c, o in zip(chosen, other))}")
    if n == "2":                                             # this reading was about friction alone
        at = [(int(r[f"{r['author_chose']}_2035_friction"]), int(r[("astra" if r["author_chose"] == "fable" else "fable") + "_2035_friction"])) for r in rs]
        print(f"    at friction, the reading that keeps more for people on {sum(a > b for a, b in at)}, less on {sum(a < b for a, b in at)}")
    print(f"    machines take {st.mean(chosen):.1f}% by the readings chosen, {st.mean(v['fable']):.1f}% by Fable's, {st.mean(v['astra']):.1f}% by Astra's")

# 5. The trials on those same tasks after the rules had been changed
print("\nTrials on the 20 tasks, after the rules had changed, 2035")
choice = {(r["run"], r["id"]): r for r in read(TESTS / "blind-readings.csv")}
for (run, model, year, scoring), tasks in S.items():
    if "trial" in scoring and year == "2035":
        chosen = {i: {k: int(q[f"{q['author_chose']}_2035_{k}"]) for k in STEPS} for i in tasks for q in [choice[tuple(i.removeprefix('run ').split(': '))]]}
        print(f"  run {run}, {scoring}, {NAMES[model]}: machines take {st.mean(map(share, tasks.values())):.1f}% against {st.mean(map(share, chosen.values())):.1f}% by the readings chosen; "
              f"friction at another level on {sum(tasks[i]['friction'] != chosen[i]['friction'] for i in tasks)} of {len(tasks)}; 30 or more points apart on {sum(abs(share(tasks[i]) - share(chosen[i])) >= 30 - 1e-6 for i in tasks)}")

# 6. How often each model keeps anything at trust in 2045, where kappa has almost nothing to measure
print("\nTrust above none in 2045, on all tasks:", ", ".join(f"{NAMES[n]} on {sum(levels(r, m, '2045')['trust'] > 0 for r in final)}" for m, n in (("fable", "claude-fable-5-2"), ("astra", "gpt-6.3-astra"))), f"of {len(final):,};",
      "either on {}, both on {}".format(*(sum(f(levels(r, m, "2045")["trust"] > 0 for m in ("fable", "astra")) for r in final) for f in (any, all))))

# 7. The side test: does the job around a task change its score?
side = collections.defaultdict(list)
for r in read(TESTS / "side-test.csv"):
    side[r["statement"]].append({k: int(r[k]) for k in STEPS})
print(f"\nSide test: {len(side)} statements in six jobs each. The gate is at the same level in all six for {sum(len({v['gate'] for v in vs}) == 1 for vs in side.values())} of them,",
      f"and the share to machines ranges over {st.mean(max(map(share, vs)) - min(map(share, vs)) for vs in side.values()):.0f} points on average.")
