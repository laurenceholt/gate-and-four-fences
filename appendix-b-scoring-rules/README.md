# Appendix B: the scoring rules

This folder holds the written rules that the AI models scored by. They put the method of [Appendix A](../appendix-a-method) as directions to a scorer.

| File | What it holds |
|---|---|
| [rules-2045.txt](rules-2045.txt) | The rules for 2045, as both models received them |
| [rules-2035.txt](rules-2035.txt) | The rules for 2035, as both models received them. Part 1 repeats the rules for 2045, and Part 2 says what differs in 2035. |

The rules call 2045 "the long run", because the state that they describe is taken to last from about that date on.

## What a model received

Each request held the rules and 25 tasks. A task came with its id, its job title, and its statement in O\*NET.

Each model scored the tasks for 2045 first. The request for 2035 then showed the model its own scores and reasons for 2045 for the same tasks.

The models had no tools, no files, and no access to the web, and both worked at a high setting for reasoning effort. Neither saw the other's scores, the paper, or the author's notes. The program [score.py](../appendix-e-code/score.py) shows any of the requests in full, with the rules.

## How the rules developed

The rules were tested on samples of tasks seven times, and then on the whole catalog, before the final scoring. [Appendix D](../appendix-d-tests-and-reviews) describes the tests, says what changed in the rules after them, and holds each earlier version.
