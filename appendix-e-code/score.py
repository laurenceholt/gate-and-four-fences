"""Put tasks to an AI model under the rules of Appendix B, in the words in which the two models of the paper received them.

    python3 score.py 2045 --batch 1                              show the paper's first request
    python3 score.py 2035 --batch 1 --model gpt-6.3-astra        show the request for the same tasks in 2035, to the other model
    python3 score.py 2045 --tasks mine.csv                       show the requests for tasks of your own
    python3 score.py 2045 --tasks mine.csv --send --out mine-2045.csv
    python3 score.py 2035 --tasks mine.csv --earlier mine-2045.csv --send --out mine-2035.csv
    python3 score.py shares mine-2045.csv mine-2035.csv          work out what machines take

A request is shown in full: the instructions, which are the rules of Appendix B, and then the message with the tasks. If several
requests are shown, the instructions are the same for all of them and are printed once.

Nothing is sent without --send, and SENDING COSTS MONEY or counts against a plan. Scoring every task at both dates takes 1,126
requests a model. The paper's run cost several hundred dollars at list prices.

A file of your own needs three columns: id, occupation, and task. Score 2045 first, because each request for 2035 shows the model its
own scores and reasons for 2045. The paper's tasks go out with the rules that the models received. Your own go out with the rules in
for-reuse/, which also settle inertia in 2045 (see Appendix B). The option --rules changes that choice.
"""
import argparse
import concurrent.futures as cf
import json
import pathlib
import re
import statistics as st
import sys

from core import RULES, SCORES, STEPS, read, widths, write
from models import ask

SIZE = 25                                                    # tasks a request
NAMES = {"claude-fable-5-2": "fable", "gpt-6.3-astra": "astra"}
WORDS = ("buyer", "buyer_kind", "friction_kind", "gate_why", "gap_why", "trust_why", "friction_why", "price_why")
FLAGS = ("upkeep", "trust_backwards", "friction_backwards", "price_backwards")
KINDS = {"buyer_kind": {"outside", "inside", "public"}, "friction_kind": {"rule", "inertia", "both"}}
COLUMNS = ["id", "model", "occupation", "task", "upkeep", "buyer", "buyer_kind", "workers_people", "gate", "gate_why", "gap", "gap_why", "trust", "trust_backwards", "trust_why",
           "friction", "friction_kind", "friction_backwards", "friction_why", "price", "price_backwards", "price_why"]


def rules(year, which):
    return (RULES / ("for-reuse" if which == "reuse" else "") / f"rules-{year}.txt").read_text(encoding="utf-8")


def paper_batches():
    """The paper's 563 batches: the tasks in the order of their ids, 25 at a time, the 300 of the last test run (U001 to U300) first."""
    rows = sorted(read(SCORES / "scores.csv"), key=lambda r: (r["id"][0] != "U", r["id"]))
    return [b for first in ("U", "T") for part in [[r for r in rows if r["id"][0] == first]] for b in (part[i:i + SIZE] for i in range(0, len(part), SIZE))]


def describe(p):
    """A model's reply for 2045 as one line, which its request for 2035 repeats."""
    if p["upkeep"] == "1":
        return "Long run: set aside as upkeep."
    parts = [f"Long run: buyer {p['buyer']} ({p['buyer_kind']})."]
    if p["workers_people"] != "":
        parts.append(f"workers_people {p['workers_people']}.")
    for k in STEPS:
        s = f"{k} {p[k]}"
        if k == "friction" and p["friction_kind"]:
            s += f" [{p['friction_kind']}]"
        if p.get(k + "_backwards") == "1":
            s += " (runs backwards)"
        if p[k + "_why"]:
            s += f": {p[k + '_why'].rstrip('.')}"
        parts.append(s + ".")
    return " ".join(parts)


def message(batch, earlier=None):
    """The request that goes with the rules. earlier holds the same model's replies for 2045, by id, when the year is 2035."""
    lines = [f"Score these {len(batch)} tasks" + (" for 2035." if earlier else ".")]
    for t in batch:
        lines.append(f"\n[{t['id']}]\nJob: {t['occupation']}\nTask: {t['task']}" + (f"\n{describe(earlier[t['id']])}" if earlier else ""))
    return "\n".join(lines)


def parse(text, batch):
    """The reply as rows in the format of appendix C, or a ValueError that says what is wrong with it."""
    body = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip())
    start, end = body.find("["), body.rfind("]")
    if start < 0 or end < 0:
        raise ValueError("no JSON array in the reply")
    try:
        got = json.loads(body[start:end + 1])
    except json.JSONDecodeError:                             # a comma left before a closing bracket is the only slip repaired
        got = json.loads(re.sub(r",\s*([}\]])", r"\1", body[start:end + 1]))
    if [r.get("id") for r in got] != [t["id"] for t in batch]:
        raise ValueError("the ids of the reply are not those of the request")
    out = []
    for r, t in zip(got, batch):
        row = {"id": t["id"], "occupation": t["occupation"], "task": t["task"]}
        for k in STEPS:
            v, back = r.get(k), k + "_backwards"
            v = int(v) if isinstance(v, str) and v.strip().isdigit() else v
            if v not in (0, 1, 2, 3, 4) and str(v).strip().upper() == "B" and k in ("trust", "friction", "price"):      # "B" for a fence that runs backwards
                r[back], v = True, 0
            if v not in (0, 1, 2, 3, 4) and (k == "price" and v is None or r.get(back) and k in ("trust", "friction", "price")):
                v = 0
            if v not in (0, 1, 2, 3, 4) or isinstance(v, bool):
                raise ValueError(f"{t['id']}: no level at {k}")
            row[k] = v
        for k in WORDS:
            row[k] = " ".join(str(r.get(k) or "").split())
        for k, allowed in KINDS.items():
            row[k] = row[k].lower() if row[k].lower() in allowed else ""
        for k in FLAGS:
            row[k] = int(bool(r.get(k)))
        w = r.get("workers_people")
        w = int(w) if isinstance(w, str) and w.strip().isdigit() else w
        row["workers_people"] = w if w in (0, 1, 2, 3, 4) and not isinstance(w, bool) else ""
        out.append(row)
    return out


def shares(files):
    """What machines take of each task, averaged over the models in the files."""
    out = []
    for path in files:
        by, rows = {}, read(path)
        year = "2035" if "2035" in pathlib.Path(path).name else "2045"
        aside = {r["id"] for r in rows if str(r["upkeep"]) == "1"}
        for r in rows:
            v = {k: int(r[k]) for k in STEPS}
            if year == "2045" and r["friction_kind"] == "inertia":
                v["friction"] = 0
            by.setdefault(r["id"], []).append((r["task"], widths(v)[-1]))
        print(f"\n{path} (read as {year}): share of each task that machines take")
        for i, v in by.items():
            print(f"  {i}  " + ("set aside as upkeep" if i in aside else f"{st.mean(x for _, x in v):5.1f}%") + f"  {v[0][0]}")
        use = [st.mean(x for _, x in v) for i, v in by.items() if i not in aside]
        out.append(st.mean(use))
        print(f"  average of {len(use)} tasks: {out[-1]:.1f}%")
    return out


def main():
    if sys.argv[1:2] == ["shares"]:
        return shares(sys.argv[2:])
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("year", choices=["2045", "2035"])
    a.add_argument("--batch", default="1", help="one of the paper's 563 batches, or all")
    a.add_argument("--tasks", help="a CSV file of your own, with the columns id, occupation, and task")
    a.add_argument("--model", default="claude-fable-5-2")
    a.add_argument("--effort", default="high")
    a.add_argument("--earlier", help="for 2035: the file of the model's replies for 2045")
    a.add_argument("--rules", choices=["paper", "reuse"])
    a.add_argument("--send", action="store_true", help="send the requests, which costs money")
    a.add_argument("--out", help="the CSV file for the replies; tasks that it already holds are not sent again")
    a.add_argument("--workers", type=int, default=4, help="requests at a time")
    a = a.parse_args()
    label = NAMES.get(a.model, a.model)
    if a.tasks:
        rows = read(a.tasks)
        batches = [rows[i:i + SIZE] for i in range(0, len(rows), SIZE)]
    else:
        batches = paper_batches()
        batches = batches if a.batch == "all" else [batches[int(a.batch) - 1]]
    earlier = None
    if a.year == "2035":
        source = a.earlier or (None if a.tasks else SCORES / "replies-2045.csv")
        if not source:
            sys.exit("a request for 2035 needs --earlier, the file of the model's replies for 2045")
        earlier = {r["id"]: r for r in read(source) if r["model"] == label}
    text = rules(a.year, a.rules or ("reuse" if a.tasks else "paper"))
    if not a.send:
        print(f"INSTRUCTIONS\n\n{text.strip()}\n\n\nMESSAGE\n")
        print("\n\n----------\n\n".join(message(b, earlier) for b in batches))
        print(f"\n({len(batches)} request{'s' * (len(batches) > 1)}. Nothing was sent.)", file=sys.stderr)
        return
    if not a.out:
        sys.exit("--send needs --out, the file for the replies")
    done = read(a.out) if pathlib.Path(a.out).exists() else []
    have = {(r["model"], r["id"]) for r in done}
    todo = [b for b in ([t for t in b if (label, t["id"]) not in have] for b in batches) if b]
    print(f"sending {len(todo)} requests to {a.model}")

    def one(b):
        for attempt in (1, 2):                               # a malformed reply is asked for once more
            try:
                return parse(ask(a.model, a.effort, text, message(b, earlier)), b)
            except (ValueError, RuntimeError) as e:
                print(f"  {b[0]['id']} to {b[-1]['id']}, attempt {attempt}: {e}")
        return []
    with cf.ThreadPoolExecutor(a.workers) as pool:
        for new in pool.map(one, todo):
            done += [{**r, "model": label} for r in new]
            if done:
                write(a.out, [{k: r[k] for k in COLUMNS} for r in done])
    print(f"{len(done)} replies in {a.out}")


if __name__ == "__main__":
    main()
