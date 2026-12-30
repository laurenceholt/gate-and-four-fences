"""Work out the results from the models' levels, and write them beside the levels.

    python3 derive.py              work everything out again from the levels in scores.csv
    python3 derive.py --restore    first put back the levels that the models gave, from the two files of replies

To see what a different judgment would change, edit a level in appendix-c-scores/scores.csv (the columns that start with
fable_ and astra_), or a value of KEEP in core.py, and run this program. It rewrites the result columns of scores.csv and the
whole of occupations.csv, occupation-groups.csv, and roles.csv, and the figures in kinds-of-work.csv.
"""
import collections
import statistics as st
import sys

from core import KEEP, MODELS, SCORES, STEPS, YEARS, average, employment, is_counted, levels, read, widths, write

GROUPS = {
    "11": "Management", "13": "Business and financial operations", "15": "Computer and mathematical", "17": "Architecture and engineering",
    "19": "Life, physical, and social science", "21": "Community and social service", "23": "Legal", "25": "Educational instruction and library",
    "27": "Arts, design, entertainment, sports, and media", "29": "Healthcare practitioners and technical", "31": "Healthcare support",
    "33": "Protective service", "35": "Food preparation and serving related", "37": "Building and grounds cleaning and maintenance",
    "39": "Personal care and service", "41": "Sales and related", "43": "Office and administrative support", "45": "Farming, fishing, and forestry",
    "47": "Construction and extraction", "49": "Installation, maintenance, and repair", "51": "Production", "53": "Transportation and material moving"}
ABOUT = ["id", "onet_soc", "occupation", "onet_task_id", "task", "importance", "relevance", "times_a_year"]
GIVEN = [f"{m}_{y}_{k}" for y in YEARS for m in MODELS for k in ("upkeep", "gate", "gap", "trust", "friction", "friction_kind", "price")]

rows = read(SCORES / "scores.csv")
if "--restore" in sys.argv:
    given = {(r["model"], y, r["id"]): r for y in YEARS for r in read(SCORES / f"replies-{y}.csv")}
    for r in rows:
        for name in GIVEN:
            m, y, k = name.split("_", 2)
            r[name] = given[m, y, r["id"]][k]

# 1. Each task
W = {}                                                       # (scorer, year, id) -> the six widths, unrounded
for r in rows:
    r["counted"] = int(is_counted(r))
    for y in YEARS:
        for m in MODELS:
            W[m, y, r["id"]] = widths(levels(r, m, y))
        W["both", y, r["id"]] = average(r, y)
        for m in MODELS:
            r[f"{m}_{y}_friction_used"] = levels(r, m, y)["friction"]
        for k, w in zip(STEPS[:-1], W["both", y, r["id"]][1:]):
            r[f"after_{k}_{y}"] = round(w, 2)
        r[f"machines_take_{y}"] = round(W["both", y, r["id"]][-1], 2)
        for m in MODELS:
            r[f"machines_take_{y}_{m}"] = round(W[m, y, r["id"]][-1], 2)
        r[f"points_apart_{y}"] = round(abs(W["fable", y, r["id"]][-1] - W["astra", y, r["id"]][-1]), 2)
RESULT = ["counted"] + [n for y in YEARS for n in (
    ["fable_2045_friction_used", "astra_2045_friction_used"] if y == "2045" else []) + [f"after_{k}_{y}" for k in STEPS[:-1]] + [
    f"machines_take_{y}", f"machines_take_{y}_fable", f"machines_take_{y}_astra", f"points_apart_{y}"]]
write(SCORES / "scores.csv", [{n: r[n] if n == "counted" or n not in RESULT or r["counted"] else "" for n in ABOUT + GIVEN + RESULT} for r in rows])
counted = [r for r in rows if r["counted"]]


# 2. Occupations and groups of occupations: the average of their tasks, each task counting once
def table(name, key, label):
    inside = collections.defaultdict(list)
    for r in rows:
        inside[key(r)].append(r)
    out = []
    for g, rs in sorted(inside.items()):
        use = [r for r in rs if r["counted"]]
        row = {**label(g, rs), "core_tasks": len(rs), "tasks_counted": len(use)}
        for y in YEARS:
            mean = [st.mean(W["both", y, r["id"]][i] for r in use) for i in range(6)]
            row |= {f"after_{k}_{y}": round(w, 2) for k, w in zip(STEPS[:-1], mean[1:])}
            row[f"machines_take_{y}"] = round(mean[-1], 2)
            row |= {f"machines_take_{y}_{m}": round(st.mean(W[m, y, r["id"]][-1] for r in use), 2) for m in MODELS}
        out.append(row)
    write(SCORES / name, out)
    return out


staff = employment({r["onet_soc"] for r in rows})            # US employees, blank where the survey gives no figure
jobs = table("occupations.csv", lambda r: (r["onet_soc"], r["occupation"]), lambda g, rs: {"onet_soc": g[0], "occupation": g[1], "employment": "" if staff[g[0]] is None else round(staff[g[0]])})
table("occupation-groups.csv", lambda r: r["onet_soc"][:2], lambda g, rs: {"soc_group": g, "group": GROUPS[g], "occupations": len({r["onet_soc"] for r in rs})})

# 3. Kinds of work and roles. Two models sorted every task into a kind, and each sort counts for half.
kinds = read(SCORES / "kinds-of-work.csv")
sort = {r["id"]: (r["sort_1"], r["sort_2"]) for r in read(SCORES / "kinds-by-task.csv")}
role_of = {k["code"]: k["role"] for k in kinds}
total = {y: sum(100 - W["both", y, r["id"]][-1] for r in counted) for y in YEARS}


def measure(codes_or_roles, of):
    n, kept = collections.Counter(), collections.Counter()
    for r in counted:
        for c in sort[r["id"]]:
            n[of(c)] += 0.5
            for y in YEARS:
                kept[of(c), y] += (100 - W["both", y, r["id"]][-1]) / 2
    return {c: {"tasks": n[c], "pct_of_tasks": round(100 * n[c] / len(counted), 2),
                **{f"people_keep_{y}": round(kept[c, y] / n[c], 2) for y in YEARS},
                **{f"pct_of_all_that_people_keep_{y}": round(100 * kept[c, y] / total[y], 2) for y in YEARS}} for c in codes_or_roles}


by_kind = measure([k["code"] for k in kinds], lambda c: c)
write(SCORES / "kinds-of-work.csv", [{**{n: k[n] for n in ("code", "kind", "definition", "role")}, **by_kind[k["code"]]} for k in kinds])
names = list(dict.fromkeys(k["role"] for k in kinds))
by_role = measure(names, lambda c: role_of[c])
write(SCORES / "roles.csv", [{"role": n, "kinds": " ".join(k["code"] for k in kinds if k["role"] == n), **by_role[n]} for n in names])

print(f"{len(rows):,} tasks in {len(jobs)} occupations; {len(counted):,} counted, {len(rows) - len(counted)} set aside")
for y in YEARS:
    print(y, "machines take", " | ".join(f"{m}: {st.mean(W[m, y, r['id']][-1] for r in counted):.2f}%" for m in ("fable", "astra", "both")))
if KEEP != [0, 0.15, 0.5, 0.85, 1.0]:
    print("KEEP has been changed, so these are not the paper's figures")
