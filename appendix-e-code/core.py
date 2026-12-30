"""What the other programs share: where the files are, the scale, and the arithmetic of the gate and four fences.

The programs use Python's standard library only and need Python 3.9 or later.
"""
import collections
import csv
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
RULES = ROOT / "appendix-b-scoring-rules"
SCORES = ROOT / "appendix-c-scores"
TESTS = ROOT / "appendix-d-tests-and-reviews"
PAPER = ROOT / "paper"

STEPS = ["gate", "gap", "trust", "friction", "price"]        # the order in which work meets them
YEARS = ("2035", "2045")
MODELS = ("fable", "astra")                                  # Claude Fable 5.2 and GPT-6.3 Astra
KEEP = [0, 0.15, 0.5, 0.85, 1.0]                             # the share kept for people at levels 0 to 4
WORDS = ["none", "a small slice", "about half", "most", "all"]


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(path, rows, names=None):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, names or list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def as_given(row, model, year):
    """The five levels as the model gave them."""
    return {k: int(row[f"{model}_{year}_{k}"]) for k in STEPS}


def levels(row, model, year):
    """The five levels as they are used. In 2045 inertia alone keeps nothing for people (Appendix B)."""
    v = as_given(row, model, year)
    if year == "2045" and row[f"{model}_{year}_friction_kind"] == "inertia":
        v["friction"] = 0
    return v


def widths(v, keep=KEEP, off=()):
    """The work still on its way to machines, in percent: at the start, then after the gate and each fence in turn.

    v holds the five levels. The last of the six numbers is the share that machines take. A step named in off keeps nothing.
    """
    w = [100.0]
    for k in STEPS:
        w.append(w[-1] * (1 - (0 if k in off else keep[v[k]])))
    return w


def average(row, year, keep=KEEP, off=()):
    """The two models' widths, averaged at each step. Levels are never averaged or rounded."""
    pair = [widths(levels(row, m, year), keep, off) for m in MODELS]
    return [(a + b) / 2 for a, b in zip(*pair)]


def is_counted(row):
    """A task that either model sets aside as upkeep, at either date, is left out of every average."""
    return all(row[f"{m}_{y}_upkeep"] == "0" for m in MODELS for y in YEARS)


def employment(occupations):
    """US employees in each occupation, in a survey of May 2025 (Appendix C). None where the survey gives no figure.

    The survey uses shorter codes than O*NET. Occupations that share one of its figures are given equal parts of it.
    """
    survey = {r["soc_code"]: r for r in read(SCORES / "employment.csv")}
    code = {o: survey[o[:7]]["bls_code"] for o in occupations}
    sharing = collections.Counter(code.values())
    return {o: int(survey[o[:7]]["employment"]) / sharing[code[o]] if survey[o[:7]]["employment"] else None for o in occupations}


def correlation(a, b):
    """Pearson's correlation. Between ranks it is Spearman's."""
    x, y = [v - sum(a) / len(a) for v in a], [v - sum(b) / len(b) for v in b]
    return sum(p * q for p, q in zip(x, y)) / (sum(p * p for p in x) * sum(q * q for q in y)) ** 0.5


def kappa(pairs, power=2):
    """Cohen's kappa for two scorers on the five levels, with quadratic weights, or linear if the power is 1. None if there is nothing to measure."""
    n, a, b = len(pairs), collections.Counter(p for p, q in pairs), collections.Counter(q for p, q in pairs)
    seen = sum(abs(p - q) ** power for p, q in pairs) / n
    chance = sum(a[i] * b[j] * abs(i - j) ** power for i in a for j in b) / n ** 2
    return 1 - seen / chance if chance else None
