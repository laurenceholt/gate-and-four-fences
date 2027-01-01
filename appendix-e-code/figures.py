"""Draw the two figures of the paper as SVG, from the two models' averaged scores.

    python3 figures.py

Reads appendix C and writes paper/figures/. Figure 1 shows the work of a task on its way to machines: a band that starts full at
the left and narrows at the gate and at each fence by what is kept there for people. Figure 2 shows the share of the work of
familiar jobs that people keep in 2045, under the seven roles. To draw the band of another task, change the list TASKS.
"""
import collections
import html
import json
import statistics as st

from core import MODELS, PAPER, SCORES, STEPS, YEARS, average, is_counted, levels, read, widths

GO, REST, INK, MUTE, POST = "#22797d", "#dfe4de", "#1b1e21", "#5c6268", "#b9c0ba"
FONT = 'font-family="Arial,Helvetica,sans-serif"'
XS, SLOPE = [14, 32, 50, 68, 86], 2.2                        # where the gate and the fences stand, in percent of the band
rows = [r for r in read(SCORES / "scores.csv") if is_counted(r)]
by = {r["id"]: r for r in rows}
out = PAPER / "figures"
e = html.escape

TASKS = [  # the task's id in scores.csv, the words on the figure, the job
    ("T09274", "Fix or improve software", "software developer"),
    ("T07898", "Drive a heavy truck", "truck driver"),
    ("T03616", "Steer an airliner on its route", "airline pilot"),
    ("T06245", "Repair plumbing", "plumber"),
    ("T08269", "Cut hair", "hairdresser"),
    ("U169", "Represent a client in court", "lawyer"),
    ("T04892", "Diagnose a patient", "family doctor"),
    ("U081", "Teach pupils, singly and in groups", "elementary school teacher"),
    ("T01900", "Counsel a client", "mental health counselor"),
    ("T09904", "Support a child's emotional growth", "childcare worker"),
    ("T01086", "Perform for a live audience", "musician or singer"),
]
ROLES = [  # role, familiar jobs of which it holds the largest part
    ("Playing sport and games", [("Athletes", ["Athletes and Sports Competitors"]), ("Coaches", ["Coaches and Scouts"])]),
    ("Performing and directing live shows", [("Dancers", ["Dancers"]), ("Musicians and singers", ["Musicians and Singers"]), ("Actors", ["Actors"])]),
    ("Leading worship and ceremonies", [("Clergy", ["Clergy"])]),
    ("Making art and craft of one's own", [("Craft artists", ["Craft Artists"]), ("Creative writers", ["Poets, Lyricists and Creative Writers"]), ("Fine artists", ["Fine Artists, Including Painters, Sculptors, and Illustrators"])]),
    ("Raising the young, teaching, and coaching", [("Special education teachers", "Special Education Teachers"), ("Nannies", ["Nannies"]), ("Elementary school teachers", ["Elementary School Teachers, Except Special Education"])]),
    ("Caring for the old, the sick, and the troubled", [("Mental health counselors", ["Mental Health Counselors"]), ("Family doctors", ["Family Medicine Physicians"]), ("Registered nurses", ["Registered Nurses"]), ("Home health aides", ["Home Health Aides"])]),
    ("Governing, justice, and community", [("Judges", ["Judges, Magistrate Judges, and Magistrates"]), ("Chief executives", ["Chief Executives"])]),
]


def avg(r, y):
    return [w / 100 for w in average(r, y)]


def band(x0, y0, wide, tall, w):
    """One band, its top left corner at x0, y0."""
    v = [0.0 if q < 0.005 else max(q, 0.9 / tall) for q in w]
    pts, cur = [(0, v[0])], v[0]
    for x, nw in zip(XS, v[1:]):
        if abs(nw - cur) >= 0.004:
            pts += [(x - SLOPE, cur), (x + SLOPE, nw)]
            cur = nw
        if cur == 0:                                         # nothing left, so the band ends here
            break
    else:
        pts.append((100, cur))
    mid, sx = y0 + tall / 2, wide / 100
    edge = [f"{x0 + x * sx:.2f},{mid - tall / 2 * h:.2f}" for x, h in pts] + [f"{x0 + x * sx:.2f},{mid + tall / 2 * h:.2f}" for x, h in reversed(pts)]
    return f'<rect x="{x0}" y="{y0}" width="{wide}" height="{tall}" fill="{REST}"/><polygon points="{" ".join(edge)}" fill="{GO}"/>'


def text(x, y, s, size=7.6, fill=INK, anchor="start", weight=400, extra=""):
    return f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}"{extra}>{s}</text>'


def pct(x):
    return str(int(100 * x + 0.5))


# figure 1
W, WIDE = 468, 123
X = {"2035": 152, "2045": 317}
HEAD = {"2035": ("2035", "assumed date for machines doing", "nearly all screen-based cognitive work"), "2045": ("2045", "assumed date for machines doing", "all physical work as well")}
s, y = [], 0
for yr in YEARS:
    s.append(text(X[yr], 8, HEAD[yr][0], 8.4, weight=700))
    s.append(text(X[yr], 17.5, HEAD[yr][1], 7.2, MUTE) + text(X[yr], 26, HEAD[yr][2], 7.2, MUTE))
    s.append(text(X[yr] + WIDE + 26, 17.5, "Machines", 7.2, MUTE, "end") + text(X[yr] + WIDE + 26, 26, "take", 7.2, MUTE, "end"))
for i, (color, words) in enumerate(((GO, "work on its way to machines"), (REST, "work kept for people"))):
    s.append(f'<rect x="0" y="{11.2 + 10.5 * i:.1f}" width="11" height="6.6" fill="{color}"/>' + text(15, 17.2 + 10.5 * i, words, 7.2, MUTE))
top = 49
big = 25
mean = {yr: [st.mean(avg(r, yr)[i] for r in rows) for i in range(6)] for yr in YEARS}
step, first = 20, top + big + 18
bottom = first + step * len(TASKS) - 7
for yr in YEARS:                                              # light posts behind the bands, and their names
    for k, q in zip(STEPS, XS):
        px = X[yr] + q * WIDE / 100
        s.append(f'<path d="M{px:.2f} {top - 10}V{bottom:.2f}" stroke="{POST}" stroke-width=".45" fill="none"/>')
        s.append(text(px, top - 12.5, k, 6.8, INK, "middle"))
s.append(text(0, top + big / 2 - 1.2, f"All {len(rows):,} tasks", 8.4, weight=700) + text(0, top + big / 2 + 8, "the average", 7.2, MUTE))
for yr in YEARS:
    s.append(band(X[yr], top, WIDE, big, mean[yr]))
    for q, v in zip([7, 23, 41, 59, 77], mean[yr]):
        s.append(text(X[yr] + q * WIDE / 100, top + big / 2 + 2.6, pct(v), 7.2, "#ffffff", "middle"))
    s.append(text(X[yr] + WIDE + 26, top + big / 2 + 3.6, pct(mean[yr][-1]) + "%", 10.5, INK, "end", 700))
s.append(f'<path d="M0 {top + big + 8.5}H{W}" stroke="{POST}" stroke-width=".6"/>')
log = {"all tasks": {yr: [round(100 * v, 2) for v in mean[yr]] for yr in YEARS}}
for i, (uid, words, job) in enumerate(TASKS):
    r, y = by[uid], first + i * step
    s.append(text(0, y + 4.6, e(words, quote=False), 7.9) + text(0, y + 12.6, e(job), 6.9, MUTE))
    log[uid] = {"task": r["task"], "job": r["occupation"], "shown as": f"{words} ({job})"}
    for yr in YEARS:
        w = avg(r, yr)
        s.append(band(X[yr], y, WIDE, 11.5, w))
        s.append(text(X[yr] + WIDE + 26, y + 8.6, pct(w[-1]) + "%", 8.4, INK, "end", 500))
        log[uid][yr] = {"average": [round(100 * v, 1) for v in w], **{m: round(widths(levels(r, m, yr))[-1], 1) for m in MODELS}}
H = bottom + 3
(out / "figure-1.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.1f}" {FONT} role="img" aria-label="How much of the work passes to machines at each step, for all tasks and for {len(TASKS)} familiar ones"><rect width="{W}" height="{H:.1f}" fill="#fff"/>{"".join(s)}</svg>', encoding="utf-8")

# figure 2
W2, LX, BX, BW = 225, 6, 103, 100
job = collections.defaultdict(list)
for r in rows:
    job[r["occupation"]].append(1 - avg(r, "2045")[-1])
t, y, log2 = [], 0, {}
bars = {}
for role, jobs in ROLES:
    for words, names in jobs:
        names = [j for j in job if j.startswith(names)] if isinstance(names, str) else names
        v = [x for j in names for x in job[j]]
        assert v, words
        m = round(st.mean(v), 9)                             # so that the last digit does not depend on the order of the sum
        bars.setdefault(role, []).append((m, words, names, len(v)))
    bars[role].sort(key=lambda b: -b[0])                     # the jobs of a role run from the longest bar to the shortest
for role in sorted(bars, key=lambda r: -bars[r][0][0]):      # and the roles from the one with the longest bar down
    y += 9
    t.append(text(0, y, e(role, quote=False), 7.6, weight=700))
    y += 2.4
    for m, words, names, many in bars[role]:
        log2[words] = {"role": role, "jobs": names, "tasks": many, "people keep": round(100 * m, 1)}
        t.append(text(LX, y + 7.1, e(words), 7.3) + f'<rect x="{BX}" y="{y + 1.4:.2f}" width="{BW * m:.2f}" height="6.6" fill="{GO}"/>' + text(BX + BW * m + 3, y + 7.1, pct(m) + "%", 7.3))
        y += 9.4
    y += 2.2
(out / "figure-2.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2} {y:.1f}" {FONT} role="img" aria-label="Share of the work of familiar jobs that people keep at the second date, by role"><rect width="{W2}" height="{y:.1f}" fill="#fff"/>{"".join(t)}</svg>', encoding="utf-8")
(out / "figures.json").write_text(json.dumps({"figure 1": log, "figure 2": log2}, indent=1, ensure_ascii=False), encoding="utf-8")   # the numbers drawn
print("figure-1.svg shows all tasks and", len(TASKS), "examples; figure-2.svg shows", len(log2), "jobs")
