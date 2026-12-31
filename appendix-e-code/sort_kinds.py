"""Sort the tasks into kinds of work, in the words in which the paper's sorting models received them. No request shows a score.

    python3 sort_kinds.py list a                     show the request that drew up the first list of kinds (list b for the second)
    python3 sort_kinds.py tasks --batch 1            show the first of the 47 requests that sorted every task
    python3 sort_kinds.py tasks --batch all --send --model claude-opus-5-6 --out my-sort.csv

Nothing is sent without --send, and SENDING COSTS MONEY or counts against a plan.

The paper's kinds were made in three steps. Claude Opus 5.6 (list a) and Claude Sonnet 5.5 (list b) each sorted the same 600 tasks into
kinds of their own. Claude then merged the two lists into the 32 kinds of kinds-of-work.csv, and added a last one for tasks that fit
none. Last, Claude Sonnet 5.5 (sort_1) and Claude Opus 5.6 (sort_2) sorted all the tasks into those kinds. The seven roles are the
author's grouping of 23 of the 32 kinds.
"""
import argparse
import pathlib
import random
import sys
from fractions import Fraction

from core import SCORES, STEPS, TESTS, levels, read, write
from models import ask

HUNDREDTHS = [0, 15, 50, 85, 100]
IN_ORDER = "PERF HOST DIRE SPOR MAKE WORS FUNE COMF COUN PLAY ORDE ENCO LIFE TEAC LESS GRAD PARE CARE EVEN BOAR FOOD SERV DIAG TREA EXPL JUDG POLI VOUC STAF TRAI ADVI SCHO NONE".split()
LIST_SYSTEM = "You sort work tasks into kinds for a researcher. You have no tools and need none."
LIST_ASK = """Below are 600 work tasks from an official American list of what people do in their jobs. Each line has the task's id, the job it belongs to, and the task.

Sort the tasks into kinds of work, according to what the person doing the task is actually doing. Work from the tasks up. Read them all first, and only then decide what kinds there are. Use as many or as few kinds as the tasks call for. A kind can run across several jobs, and the tasks of one job can fall under several kinds, so do not simply sort by job or by industry.

Name each kind in two to seven plain words. Give each a definition of one or two sentences that says what belongs in it and what does not, so that somebody else could sort new tasks the same way. Give every task exactly one kind. Put a task that fits none of them under "other".

Return only JSON, with no other text and no code fence, in this form:
{"kinds": [{"name": "", "definition": ""}], "tasks": {"T00001": "name of its kind"}}

THE TASKS
"""
SORT_SYSTEM = "You sort work tasks into kinds for a researcher, using a fixed list of kinds. You have no tools and need none."
SORT_ASK = """Each line below has a work task from an official American list: its id, the job it belongs to, and the task. Give each task the one kind that best describes what the person doing it is actually doing. Go by the task itself and use the job only to understand it. Most tasks in the full list fit none of the special kinds, so use the last kind freely.

THE KINDS
{kinds}

Return only lines of the form id,code with one line for each task, in the order given, and nothing else.

THE TASKS
"""

# The kinds were drawn up after the first full scoring (Appendix D), when Fable's were the only full set of scores.
first = {r["id"]: r for r in read(TESTS / "first-full-scoring.csv")}
rows = [{**first[r["id"]], **{k: r[k] for k in ("id", "occupation", "task")}} for r in read(SCORES / "scores.csv") if first[r["id"]]["fable_2035_upkeep"] == first[r["id"]]["fable_2045_upkeep"] == "0"]
lines = lambda rs: "\n".join(f"{r['id']} | {r['occupation']} | {r['task']}" for r in rs)


def kept(r):
    """The percentage of a task that people keep in 2045 by Fable's levels in the first full scoring, worked out exactly."""
    share = Fraction(1)
    for k in STEPS:
        share *= Fraction(100 - HUNDREDTHS[levels(r, "fable", "2045")[k]], 100)
    return 100 * (1 - share)


def the_600():
    """Every task of which people keep 45% or more, and a random draw from those of which they keep 20 to 45%."""
    top, middle = [r for r in rows if kept(r) >= 45], [r for r in rows if 20 <= kept(r) < 45]
    return top + random.Random(20261227).sample(middle, 600 - len(top))


def list_request(which):
    pick = the_600()
    random.Random({"a": 1, "b": 2}[which]).shuffle(pick)
    return LIST_ASK + lines(pick)


def sort_batches(size=300):
    mixed = rows[:]
    random.Random(7).shuffle(mixed)
    return [mixed[i:i + size] for i in range(0, len(mixed), size)]


def sort_request(batch):
    kinds = {k["code"]: k for k in read(SCORES / "kinds-of-work.csv")}
    return SORT_ASK.format(kinds="\n".join(f"{c}. {kinds[c]['kind']}: {kinds[c]['definition']}" for c in IN_ORDER)) + lines(batch)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("what", choices=["list", "tasks"])
    a.add_argument("which", nargs="?", default="a", choices=["a", "b"])
    a.add_argument("--batch", default="1", help="1 to 47, or all")
    a.add_argument("--model", default="claude-opus-5-6")
    a.add_argument("--effort", default="low")
    a.add_argument("--send", action="store_true", help="send the requests, which costs money")
    a.add_argument("--out", help="the file for the reply")
    a = a.parse_args()
    if a.send and not a.out:
        sys.exit("--send needs --out, the file for the reply")
    if a.what == "list":
        if a.send:
            pathlib.Path(a.out).write_text(ask(a.model, a.effort, LIST_SYSTEM, list_request(a.which)), encoding="utf-8")
        else:
            print(LIST_SYSTEM, list_request(a.which), sep="\n\n")
        return
    batches = sort_batches()
    batches = batches if a.batch == "all" else [batches[int(a.batch) - 1]]
    if not a.send:
        print(SORT_SYSTEM, *(sort_request(b) for b in batches), sep="\n\n")
        return
    got = {}
    for b in batches:
        for attempt in range(3):                             # tasks missing from a reply are asked for again, twice at most
            todo = [r for r in b if r["id"] not in got]
            if todo:
                for line in ask(a.model, a.effort, SORT_SYSTEM, sort_request(todo)).splitlines():
                    p = [x.strip() for x in line.split(",")]
                    if len(p) == 2 and p[1] in IN_ORDER and p[0] in {r["id"] for r in todo}:
                        got[p[0]] = p[1]
        write(a.out, [{"id": i, "kind": c} for i, c in got.items()], ["id", "kind"])
    print(f"{len(got)} tasks sorted, in {a.out}")


if __name__ == "__main__":
    main()
