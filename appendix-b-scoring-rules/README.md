# Appendix B: the scoring rules

This folder holds the written rules that the AI models scored by. They put the method of [Appendix A](../appendix-a-method) as directions to a scorer.

| File | What it holds |
|---|---|
| [rules-2045.txt](rules-2045.txt) | The rules for 2045, as both models received them |
| [rules-2035.txt](rules-2035.txt) | The rules for 2035, as both models received them. Part 1 repeats the rules for 2045, and Part 2 says what differs in 2035. |
| [for-reuse/rules-2045.txt](for-reuse/rules-2045.txt) | The rules for 2045 with one more assumption written into them, described below |
| [for-reuse/rules-2035.txt](for-reuse/rules-2035.txt) | The rules for 2035 with the same assumption written into Part 1 |

New scoring should use the files in `for-reuse`. The rules call 2045 "the long run", because the state that they describe is taken to last from about that date on.

## What a model received

Each request held the rules and 25 tasks. A task came with its id, its job title, and its statement in O\*NET.

Each model scored the tasks for 2045 first. The request for 2035 then showed the model its own scores and reasons for 2045 for the same tasks.

The models had no tools, no files, and no access to the web, and both worked at a high setting for reasoning effort. Neither saw the other's scores, the paper, or the author's notes. The program [score.py](../appendix-e-code/score.py) shows any of the requests in full, with the rules.

## One assumption about 2045 that the rules left open

Friction has two parts. One is rules that require a person, and the other is inertia, the slowness of organizations to change.

The rules for 2045 say that inertia keeps no work for people in private firms that face competition. For employers that face weak competition they set no general level. These are government, public schools, health care, nonprofit organizations, and regulated monopolies.

The two models filled that opening differently. Fable kept a small slice for people through inertia alone on 856 tasks, and Astra on 54.

The author settled the assumption after the scoring. By 2045 inertia alone keeps no work for people with any employer. Where no rule requires a person and no buyer asks for one, the workers themselves hand the task to a machine, because that saves them effort. A teacher who is free to let a machine grade homework does so.

A program applies the assumption to both models' scores alike. Where a model kept work for people in 2045 through inertia alone, the level at friction is read as none. No score was changed by hand, and the assumption does not touch 2035.

With the assumption machines take 94.7% of the work in the average task in 2045, and without it 94.3%. It touches 890 of the 13,838 tasks. The scores in [Appendix C](../appendix-c-scores) keep the levels that the models gave, so either figure can be worked out.

Where a model named a rule and inertia together, its level stands. Fable did so on 790 tasks, and Astra on none. Fable gave one level for the two together, so the part that is due to inertia cannot be taken out. If each of those levels were one step lower, machines would take 95.1%.

### The two passages that changed

The rules as the models received them said:

> In employers that face weak competition, as in government, public schools, the delivery of health care, nonprofit organizations and regulated monopolies such as utilities, assume no general level for inertia.

> Score friction above 0 only if you can say why the rule or the inertia would outlast twenty years of pressure from buyers. When you do, say in "friction_kind" which part holds the work: "rule", "inertia" or "both".

The rules in `for-reuse` say:

> In employers that face weak competition, as in government, public schools, the delivery of health care, nonprofit organizations and regulated monopolies such as utilities, inertia also keeps none of the work for people. Where no rule requires a person and no buyer asks for one, assume that workers hand the task to the machine, because that saves them effort. A teacher who is free to let a machine grade homework does so. Where using machines requires several people or units to change how they work together, assume that twenty years is long enough for them to do so. Where workers keep a task for people through a contract or a labor agreement, judge it as a rule.

> Score friction above 0 only if you can say why a rule would outlast twenty years of pressure from buyers. When you do, set "friction_kind" to "rule".

Part 2 of the rules for 2035 changed only to keep in step with these passages. Its levels for 2035 are the same.

## How the rules developed

The rules were tested on samples of tasks seven times before the models scored the whole catalog. [Appendix D](../appendix-d-tests-and-reviews) describes the tests, says what changed in the rules between them, and holds each earlier version.
