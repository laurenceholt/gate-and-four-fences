"""Check the paper against its data.

    python3 check_paper.py

Every number in the paper that comes from the scores is worked out again from the levels and looked for in the text, so a number
that has drifted from the scores is reported as missing. Statements made in words are tested as well, and so is every share drawn
in the two figures. The program ends with the numbers that it does not cover, most of which are quoted from other studies.
It changes nothing.
"""
import collections
import json
import math
import re
import statistics as st
import sys

from core import KEEP, MODELS, PAPER, SCORES, STEPS, TESTS, YEARS, is_counted, levels, read, widths

text = (PAPER / "paper.md").read_text(encoding="utf-8").replace("\\", "")
f = json.loads((PAPER / "findings.json").read_text(encoding="utf-8"))
fig = json.loads((PAPER / "figures/figures.json").read_text(encoding="utf-8"))
everything = read(SCORES / "scores.csv")
rows = [r for r in everything if is_counted(r)]


def n(x):
    return int(x + 0.5)                                      # whole numbers, halves up


# 1. The shares again, from the levels, without findings.py
one = {(m, y): [widths(levels(r, m, y))[-1] for r in rows] for m in MODELS for y in YEARS}
take = {y: [(a + b) / 2 for a, b in zip(one["fable", y], one["astra", y])] for y in YEARS}
A, B = st.mean(take["2035"]), st.mean(take["2045"])
assert abs(A - f["2035"]["machines_take"]) < .01 and abs(B - f["2045"]["machines_take"]) < .01, "run findings.py first"
whole = {y: 100 * st.mean(t > 99.99 for t in take[y]) for y in YEARS}
near = {y: 100 * st.mean(abs(a - b) <= 15.01 for a, b in zip(one["fable", y], one["astra", y])) for y in YEARS}
hand = [[r for r in read(TESTS / "hand-scores.csv") if r["round"] == k] for k in "12"]
blind = len(read(TESTS / "blind-readings.csv"))


def share(rs, who):                                          # by the levels that the author or a Claude model gave
    return 100 * st.mean(math.prod(1 - KEEP[int(r[f"{who}_{s}"])] for s in STEPS) for r in rs)


by_hand = len(hand[0]) + len(hand[1])
claudes = [st.mean([share(rs, "fable"), share(rs, "opus")]) for rs in hand]
kap, held = f["kappa"], {y: f[y]["share_of_what_people_keep_by_step"] for y in YEARS}
where, sens, g = f["2045"]["where_what_people_keep_lies"], f["sensitivity: machines take"], f["groups"]
low, high = sens["values 0, .05, .25, .75, 1 (low end of each band)"], sens["values 0, .25, .75, .95, 1 (high end of each band)"]
staffed, NAMED = sens["each job weighted by its employment"], ["Janitors and Cleaners, Except Maids and Housekeeping Cleaners", "Cashiers", "Customer Service Representatives"]
three = [st.mean(t for r, t in zip(rows, take["2035"]) if r["occupation"] == j) for j in NAMED]
size = {r["occupation"]: float(r["employment"] or 0) for r in read(SCORES / "occupations.csv")}
small = sum(where[k]["pct_of_all_kept"] for k in ("sport", "performing", "worship", "art"))
SEVEN, WORD, PART = ("sport", "performing", "worship", "art", "young", "caring", "governing"), {9: "nine"}, "the seven roles' part of what people keep"
kept, kept1 = (f["what people keep in the average task in 2045"][f"none counted as {z}%"] for z in (0, 1))
timed = sens["each task weighted by Claude's estimate of its time, each job weighted by its employment"]
jobs, core = len({r["onet_soc"] for r in everything}), len(everything)
late = ("gate", "friction", "price")
runs = {(r["run"], r["year"]): float(r["machines_take"]) for r in read(TESTS / "test-runs.csv") if r["model"] == "Claude Fable 5.2"}
table = {k["code"]: k for k in read(SCORES / "kinds-of-work.csv") if k["code"] != "NONE"}
kinds = {c: k["role"] for c, k in table.items()}
grouped, first = {c: r for c, r in kinds.items() if r != "Other named kinds of work"}, len(read(SCORES / "kinds-first-sorts.csv"))

# 2. Phrases that the text must hold
want = [
    f"scored all {core:,} core tasks of {jobs} occupations",
    "about 50% of the work in the average task passes to them",
    f"about {n(B)}% does",
    f"much the same, at {n(staffed['2035'])} and {n(staffed['2045'])}%, when occupations are weighted by US employment in May 2025",
    f"People keep about {n(kept['the seven roles'])}% of the work in the average task of these roles, and {n(kept['all other tasks'])}% elsewhere",
    f"marks {core:,} tasks as core, in {jobs} occupations",
    f"We set aside {core - len(rows)} tasks that only keep a worker up to date or qualified, which leaves {len(rows):,}",
    f"within 15 points on {n(near['2035'])}% of tasks in 2035 and {n(near['2045'])}% in 2045",
    f"runs from {min(kap['2035'].values()):.2f} to {max(kap['2035'].values()):.2f} across the five steps in 2035",
    f"In 2045 it runs from {min(kap['2045'][s] for s in late):.2f} to {max(kap['2045'][s] for s in late):.2f} at the gate, friction, and price, which hold {n(sum(held['2045'][s] for s in late))}% of what people keep, and is {kap['2045']['trust']:.2f} at trust, which holds {n(held['2045']['trust'])}%",
    f"name the same kind of buyer on {n(f['the two models name the same kind of buyer, pct of tasks']['2045'])}% of tasks",
    f"rose over the test runs from {n(runs['1', '2045'])} to {n(runs['7', '2045'])}% for 2045 and from {n(runs['4', '2035'])} to {n(runs['7', '2035'])}% for 2035",
    f"scoring {by_hand} tasks by hand and choosing between two models' unlabeled readings of {blind} others on which they differed most",
    f"On those {by_hand}, a sample weighted toward tasks that people keep, the author gave machines {n(share(hand[0] + hand[1], 'author'))}% of the work in 2045",
    f"Two Claude models gave them {n(claudes[0])}% on the first {len(hand[0])} and, after the rules were revised, {n(claudes[1])}% on the other {len(hand[1])}",
    f"Machines take {n(A)}% of the work in the average task in 2035 and {n(B)}% in 2045",
    f"Machines take all or nearly all the work in {whole['2035']:.1f}% of tasks in 2035 and in {n(whole['2045'])}% in 2045",
    f"In the average US job, machines take {n(staffed['2035'])}% of the work in 2035 and {n(staffed['2045'])}% in 2045",
    f"the two figures would be {n(timed['2035'])} and {n(timed['2045'])}% (Appendix C)",
    f"In 2035 machines take {n(three[0])}% of the work of janitors, {n(three[1])}% of that of cashiers, and {n(three[2])}% of that of customer service representatives",
    f"the capability gap accounts for {n(held['2035']['gap'])}% of what people keep",
    f"Friction accounts for another {n(held['2035']['friction'])}%",
    f"The gate accounts for {n(held['2045']['gate'])}% of what people still keep, price for {n(held['2045']['price'])}%, and friction for {n(held['2045']['friction'])}%",
    f"People keep between {n(min(kept[k] for k in SEVEN))} and {n(max(kept[k] for k in SEVEN))}% of the work in the average task of each role, against {n(kept['other named kinds'])}% in the other {WORD[len(kinds) - len(grouped)]} kinds taken together and {n(kept['none of the 32 kinds'])}% in tasks that fit none of the {len(kinds)}",
    f"(Two of the nine, hosting a crowd and supervising trainees, reach {n(float(table['HOST']['people_keep_2045']))} and {n(float(table['TRAI']['people_keep_2045']))}%, but they are small.)",
    f"The seven roles hold {n(f['2045']['seven_roles']['pct_of_all_kept'])}% of what people keep, with {n(f['2045']['seven_roles']['pct_of_tasks'])}% of the tasks",
    f"together account for {n(small)}% of what people keep",
    f"Raising the young, teaching, and coaching account for {n(where['young']['pct_of_all_kept'])}% and caring for others for {n(where['caring']['pct_of_all_kept'])}%, although machines take more than four-fifths of that work",
    f"People keep {n(100 - g['47']['2035'])}% of construction work in 2035 and almost none of it in 2045",
    f"They keep {n(100 - g['25']['2035'])}% of work in education in 2035 and still keep {n(100 - g['25']['2045'])}% in 2045",
    f"at the low ends of their ranges (5, 25, and 75%), machines would take {n(low['2035'])}% of the work in 2035 and {n(low['2045'])}% in 2045. At the high ends (25, 75, and 95%) they would take {n(high['2035'])} and {n(high['2045'])}%",
    f"Had each score of none kept 1% of the work for people, machines would take {n(sens['each score of none counted as 1% kept']['2045'])}% in 2045, and the seven roles would still stand out, with {n(kept1[PART])}% of what people keep in place of {n(kept[PART])}%. Had each kept 5%, the top of its range, machines would take {n(sens['each score of none counted as 5% kept']['2045'])}%",
    f"If friction kept nothing for people and all else stayed as scored, machines would take {n(sens['friction set to none']['2035'])}% in 2035. If the capability gap kept nothing they would take {n(sens['gap set to none']['2035'])}%, and if neither kept anything, {n(sens['gap and friction set to none']['2035'])}%",
    f"The {len(fig['figure 1']) - 1} tasks were chosen",
    f"drew up {len(kinds)} kinds of work from {first} tasks",
    f"grouped {len(grouped)} of the kinds into roles",
    f"Appendix C gives all {jobs} occupations",
]
missing = [w for w in want if w not in text]

# 3. Statements in words, tested on the data
L = {r["id"]: r for r in everything}


def both(i, y, step):                                        # the levels that the two models gave a task at one step
    return {levels(L[i], m, y)[step] for m in MODELS}


in_role = collections.defaultdict(collections.Counter)       # how many of a job's tasks lie in each role, by the first word of its name
sort = {r["id"]: (r["sort_1"], r["sort_2"]) for r in read(SCORES / "kinds-by-task.csv")}
for r in rows:
    in_role[r["occupation"]].update(grouped[c].split()[0] for c in sort[r["id"]] if c in grouped)


def largest(jobs):
    total = sum((in_role[j] for j in jobs), collections.Counter())
    return max(total, key=total.get)


fr, gp = f["friction in 2035 by the kind the model gave, pct"], f["gap in 2035 by the words of the reason, pct"]
weights = [v for k, v in sens.items() if k.startswith("tasks weighted")]
others = sorted((c for c in kinds if c not in grouped), key=lambda c: -float(table[c]["people_keep_2045"]))       # the kinds outside the roles, the most kept first
ruled = [v for r in rows for m in MODELS for v in [levels(r, m, "2045")["friction"]] if v]
said = {
    "about 50% passes at the first date, by either way of counting": abs(A - 50) < 1 and abs(staffed["2035"] - 50) < 1,
    "the averages are about one point apart at each date": all(n(abs(st.mean(one["fable", y]) - st.mean(one["astra", y]))) == 1 for y in YEARS),
    "the author's tests cover under 1% of the tasks": (by_hand + blind) / core < .01,
    "two fences do nearly all the holding in 2035": held["2035"]["gap"] + held["2035"]["friction"] > 85,
    "they do in any order of the steps": f["share of what people keep by step, over all orders of the steps, lowest and highest"]["2035"]["gap and friction together"][0] > 85,
    "about four-fifths of the gap in 2035 is physical work": abs(st.mean(v["physical"] for v in gp.values()) - 80) < 4,
    "about half of friction in 2035 is inertia alone": abs(st.mean(v["inertia"] for v in fr.values()) - 50) < 4,
    "most of the rest joins inertia with a rule": all(v["both"] > 2 * v["rule"] for v in fr.values()),
    "the gap has effectively closed by 2045": held["2045"]["gap"] < .5,
    "a rule generally keeps a small slice of the work in 2045": ruled.count(1) / len(ruled) > .95,
    "nearly three-quarters of what is kept in 2045 is at the gate or at price": 72 < held["2045"]["gate"] + held["2045"]["price"] < 75,
    "what friction keeps in 2045 is chiefly in health care and education": sum(f["friction in 2045, pct in"].values()) > 60,
    "hosting a crowd and supervising trainees lead the other nine kinds, well ahead of the third": set(others[:2]) == {"HOST", "TRAI"} and float(table[others[2]]["people_keep_2045"]) < 15,
    "but they are small": sum(float(table[c]["pct_of_tasks"]) for c in others[:2]) < 1,
    "the seven roles would still stand out if none counted as 1%": min(kept1[k] for k in SEVEN) > 1.5 * kept1["other named kinds"],
    "machines take more than four-fifths of raising the young and of caring": all(where[k]["people_keep_pct_of_it"] < 20 for k in ("young", "caring")),
    "weighting by importance or frequency moves neither share by a full point": all(abs(w["2035"] - A) < 1 and abs(w["2045"] - B) < 1 for w in weights),
    "nor does weighting by employment": abs(sens["each job weighted by its employment"]["2035"] - A) < 1 and abs(sens["each job weighted by its employment"]["2045"] - B) < 1,
    "the three large occupations named have more than two million jobs each": all(size[j] > 2e6 for j in NAMED),
    "the count covers more than 150 million jobs": f["employment"]["jobs in them"] > 150e6,
    "each job in Figure 2 stands under the role that holds the largest part of it": all(largest(v["jobs"]) == v["role"].split()[0] for v in fig["figure 2"].values()),
    "a doctor's diagnosis: both models name a rule and inertia together": {L["T04892"][f"{m}_2035_friction_kind"] for m in MODELS} == {"both"},
    "people keep almost none of construction in 2045": 100 - g["47"]["2045"] < 1,
    "a singer: the gate keeps all at both dates": all(both("T01086", y, "gate") == {4} for y in YEARS),
    "a plumbing repair: the gap keeps most in 2035, and nothing is kept in 2045": both("T06245", "2035", "gap") == {3} and all(both("T06245", "2045", s) == {0} for s in STEPS),
    "an airliner: friction keeps most in 2035, and nothing is kept in 2045": both("T03616", "2035", "friction") == {3} and all(both("T03616", "2045", s) == {0} for s in STEPS),
    "a haircut: price keeps a small slice in 2045": both("T08269", "2045", "price") == {1},
    "a diagnosis: none, a small slice, a small slice, most, a small slice, or 9%": [both("T04892", "2035", s) for s in STEPS] == [{0}, {1}, {1}, {3}, {1}] and n(widths(levels(L["T04892"], "fable", "2035"))[-1]) == 9,
}

# 4. The figures: each share drawn, against the levels
keep45 = {}
for r, t in zip(rows, take["2045"]):
    keep45.setdefault(r["occupation"], []).append(100 - t)
want1 = [str(n(A)), str(n(B))] + [str(n(st.mean(widths(levels(L[i], m, y))[-1] for m in MODELS))) for i in fig["figure 1"] if i != "all tasks" for y in YEARS]
want2 = [str(n(st.mean(x for j in v["jobs"] for x in keep45[j]))) for v in fig["figure 2"].values()]
drawn = [re.findall(r">(\d+)%<", (PAPER / f"figures/figure-{k}.svg").read_text(encoding="utf-8")) for k in (1, 2)]

print(len(want) - len(missing), "of", len(want), "phrases built from the data are in the text")
for w in missing:
    print("  missing:", w)
print(sum(said.values()), "of", len(said), "statements in words hold")
for k, v in said.items():
    if not v:
        print("  does not hold:", k)
print("the figures show the shares that the levels give:", "yes" if drawn == [want1, want2] else "NO", f"({len(want1) + len(want2)} numbers)")

rest = re.sub(r"<img[^>]*>| \[[\d, ]+\]", "", text.split("**Additional material")[0])
for w in want:
    rest = rest.replace(w, " ")
rest = re.sub(r"20[34]5|figure-\d|Figure \d|Fig\. \d|Table \d", " ", rest)
print("\nnumbers in the text that this program does not check:")
for m in re.finditer(r"\d[\d,.]*\d|\d", rest):
    print("  ...", " ".join(rest[max(0, m.start() - 48):m.end() + 40].split()))
sys.exit(bool(missing) or not all(said.values()) or drawn != [want1, want2])
