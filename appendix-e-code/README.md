# Appendix E: the code

These programs produce every result and figure in the paper from the levels that the models gave. They use Python's standard library only and need Python 3.9 or later.

## Working everything out again

No step here calls an AI model. Together they take under a minute.

```bash
cd appendix-e-code
python3 derive.py              # results by task, occupation, group, and role (Appendix C)
python3 findings.py            # every number that the paper draws from the scores
python3 figures.py             # the two figures
python3 check_paper.py         # the paper's text and figures against the data
python3 tests_and_reviews.py   # the tables of Appendix D
```

Run without changes, they write the same files that are here.

## Trying another judgment

- **A score.** Edit a level in `appendix-c-scores/scores.csv` and run the programs above. `python3 derive.py --restore` puts back the levels that the models gave.
- **The value of a level.** Edit `KEEP` in `core.py`.
- **The assumption about inertia in 2045.** Edit the function `levels` in `core.py`.
- **A role.** Edit the column `role` in `appendix-c-scores/kinds-of-work.csv`.

`check_paper.py` then lists each statement in the paper that no longer holds.

## Scoring new tasks

`score.py` builds the requests that the models received and shows them in full, first the rules and then the tasks. It sends nothing unless it is told to.

```bash
python3 score.py 2045 --batch 1          # the first request of the paper
python3 score.py 2035 --batch 1          # the same tasks for 2035
python3 score.py 2045 --tasks mine.csv   # tasks from another file
```

A file of new tasks needs the columns `id`, `occupation`, and `task`. Its requests use the rules in `appendix-b-scoring-rules/for-reuse`.

With `--send` it puts the requests to a model and saves the replies. **Sending costs money or counts against a plan.** Scoring the whole catalog takes 1,126 requests a model.

```bash
python3 score.py 2045 --tasks mine.csv --send --out mine-2045.csv
python3 score.py 2035 --tasks mine.csv --earlier mine-2045.csv --send --out mine-2035.csv
python3 score.py shares mine-2045.csv mine-2035.csv
```

Claude models are called through Claude Code, which must be installed and signed in. GPT models are called through OpenAI's API, with the key in the environment variable `OPENAI_API_KEY`. A model gives slightly different scores each time, so a new run will come close to the paper's scores without matching each one. [Appendix D](../appendix-d-tests-and-reviews) shows how close.

## The programs

| Program | What it does |
|---|---|
| `core.py` | Holds the scale and the arithmetic that the others share |
| `derive.py` | Works out the results by task, occupation, group, kind of work, and role |
| `findings.py` | Works out every number that the paper draws from the scores, and how far the results depend on the choices made |
| `figures.py` | Draws the two figures |
| `check_paper.py` | Compares the paper's text and figures with the data |
| `tests_and_reviews.py` | Works out the tables of Appendix D |
| `score.py` | Builds the scoring requests, and sends them if told to |
| `sort_kinds.py` | Builds the requests that sorted the tasks into kinds of work, and sends them if told to |
| `models.py` | Calls a model, and is the only program that does |
