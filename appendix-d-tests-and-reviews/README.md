# Appendix D: tests of the rules and the author's reviews

The scoring rules were tested on samples of tasks seven times before the models scored the whole catalog. In the course of the tests the author scored 80 tasks by hand and chose between two models' readings of 40 others. This page describes the tests, the reviews, and what changed in the rules after them.

| File | What it holds |
|---|---|
| [test-runs.csv](test-runs.csv) | The share that machines take in each test run, and what each step keeps for people |
| [agreement.csv](agreement.csv) | How far two scorings of the same tasks agree, for every pair of models and for each model against itself |
| [test-scores.csv](test-scores.csv) | Every level and reason given in the seven runs and in the trials |
| [hand-scores.csv](hand-scores.csv) | The 80 tasks scored by the author, with the two models' levels beside the author's |
| [blind-readings.csv](blind-readings.csv) | The 40 tasks of which the author chose between two readings, with both readings and the choice |
| [side-test.csv](side-test.csv) | Twenty general task statements, each scored in six jobs |
| [rules](rules) | The rules as they stood for each run |

The file test-scores.csv is too large for GitHub to show as a table and is best downloaded.

All shares on this page count the levels as the paper does. The first two runs counted "about half" as 45% at the time.

## The seven test runs

| Run | Date in 2026 | Tasks | Scored by | Words in the rules for 2045 | Words in the rules for 2035 |
|---|---|---|---|---|---|
| 1 | November 21 | 1,000 drawn at random | Claude Fable 5.2 | 984 | not yet written |
| 2 | November 21 and 22 | The same 1,000 | Claude Fable 5.2 and Claude Opus 5.5 | 1,233 | not yet written |
| 3 | November 25 | The same 1,000 | Claude Fable 5.2 and Claude Opus 5.5 | 2,060 | not yet written |
| 4 | November 25 | 300 of the 1,000 | Claude Fable 5.2 | 2,188 | 2,975 |
| 5 | December 19 | 300 new ones | Claude Fable 5.2 and GPT-6.3 Astra | 2,681 | 4,829 |
| 6 | December 19 | 300 new ones | Claude Fable 5.2 and GPT-6.3 Astra | 2,707 | 5,391 |
| 7 | December 22 | 300 new ones | Claude Fable 5.2 and GPT-6.3 Astra | 2,707 | 5,877 |

Run 7 used the final rules, and its scores are kept in the final file. Fable scored the other 13,771 core tasks on December 22. Astra had scored a random tenth of the catalog by then, run 7 included, and it scored the other 12,646 tasks on December 28.

The table below gives the share of the work in the average task that machines take in each run.

| Run | 2045, Fable | 2045, the other model | 2035, Fable | 2035, the other model |
|---|---|---|---|---|
| 1 | 72.1% | | | |
| 2 | 80.1% | 79.2% (Opus) | | |
| 3 | 89.2% | 91.1% (Opus) | | |
| 4 | 90.8% | | 37.8% | |
| 5 | 95.0% | 96.6% (Astra) | 44.0% | 41.2% (Astra) |
| 6 | 94.1% | 95.4% (Astra) | 51.3% | 54.2% (Astra) |
| 7 | 94.3% | 96.0% (Astra) | 48.3% | 51.1% (Astra) |

The share for 2045 rose from 72% in the first run to about 95% from the fifth, as the author's assumptions about that date were written into the rules. The results are therefore conditional on those assumptions, which [Appendix A](../appendix-a-method) sets out with the evidence for them. The models apply them to one task at a time.

## What changed in the rules between runs

- **Run 2.** The gate and the fences were scored in sequence, each on the work that reaches it. Run 1 had scored each fence as if it stood alone. Upkeep tasks were set aside, and the scorer recorded the kind of buyer and of friction.
- **Run 3.** The assumptions for 2045 were written out, after the author had scored 50 tasks by hand. "About half" was counted as 50%. The scorer estimated how many of the workers or counterparts in a task are still people.
- **Run 4.** The first rules for 2035 were added.
- **Run 5.** The rules took in four reviews of the evidence, on how organizations adopt AI, on rules that require a person, on what buyers pay for a person, and on the oversight of machines. They also gained assumptions for seven kinds of physical work.
- **Run 6.** Five changes followed the author's first blind reading. Inertia in 2035 came to depend on whether a machine could take over a task as it stands. Trust in 2035 was limited to health care, the care of children, finance, and justice. The rules on physical work named drones, machine vision, and bench work. Each task was to be scored on its own. The capability gap came to cover human counterparts who share more with a person they know.
- **Run 7.** Three changes followed the second blind reading, all about friction in 2035. They set levels for what a named person must do, sign, or only answer for, for the supervision of workers who are still people, and for physical work in small firms. Four additions followed a trial, described below.

## Limits set in advance

Before run 5 the author approved three limits for the two models. Their results were to count as far apart if the gap broke a limit and was also clearly larger than each model's gap with itself. To measure the latter, each model scored 100 of the 300 tasks twice in runs 5 to 7.

| Measure | Limit | Run 5 | Run 6 | Run 7 | All tasks |
|---|---|---|---|---|---|
| Points between the models' average shares, 2045 | at most 5 | 1.6 | 1.4 | 1.8 | 1.9 |
| Points between the models' average shares, 2035 | at most 5 | 2.8 | 2.9 | 2.9 | 2.0 |
| Tasks on which they are 30 or more points apart, 2045 | at most 10% | 0.7% | 1.4% | 0.7% | 0.8% |
| Tasks on which they are 30 or more points apart, 2035 | at most 10% | 11.1% | 5.8% | 8.5% | 6.7% |
| Lowest weighted kappa of the five steps, 2035 | at least 0.6 | 0.59 | 0.75 | 0.65 | 0.71 |
| Lowest weighted kappa of the gate, friction, and price, 2045 | at least 0.6 | 0.61 | 0.67 | 0.63 | 0.67 |
| Weighted kappa for trust, 2045 | at least 0.6 | −0.01 | 0.67 | 0.28 | 0.32 |

Weighted kappa measures agreement beyond chance, and 1 is full agreement. The weights here are quadratic, so a disagreement by two levels counts four times as much as one by a single level. The capability gap is left out for 2045, because it keeps nothing at that date for almost every task.

Run 5 missed three limits. In 2035 the models were far apart on too many tasks, and kappa for trust was too low. In 2045 kappa for trust was too low as well. The blind readings and the changes above followed. Runs 6 and 7 were within the limits.

Kappa for trust in 2045 is below 0.6 in run 7 and on all tasks too, because the models seldom agree on where trust still keeps work for people at that date. Of the 13,838 tasks, Fable finds that it does on 123, and Astra on 182. Either model does on 255, and both on 50.

The low figure in run 7 did not count against the limit. A gap counted only if it was also clearly larger than each model's gap with itself, and here it was not. When Fable scored a third of the tasks of run 7 twice, its two scorings agreed on trust no better than Fable and Astra did, with a kappa of −0.01 against 0.28. Astra's two scorings of the same tasks agreed better, with a kappa of 0.66.

Agreement on trust in 2045 remains weak all the same. It matters little to the averages, because trust holds 3% of what people keep at that date. It matters to anyone who uses the score of a single task.

Linear weights count a disagreement by two levels twice as much as one by a single level, and most of the figures are then lower. The table gives weighted kappa on all tasks.

| Step | 2035, quadratic weights | 2035, linear weights | 2045, quadratic weights | 2045, linear weights |
|---|---|---|---|---|
| Gate | 0.79 | 0.71 | 0.79 | 0.72 |
| Capability gap | 0.87 | 0.76 | left out | left out |
| Trust | 0.73 | 0.73 | 0.32 | 0.32 |
| Friction | 0.71 | 0.65 | 0.67 | 0.67 |
| Price | 0.74 | 0.66 | 0.71 | 0.70 |

## The author's scores by hand

The author scored 50 tasks after run 2 and 30 others after run 3, all for 2045. The sheet showed the job and the task, and no model's score.

The tasks came from the 1,000 of the first runs. They were drawn from five bands of the share that Fable had given machines in run 2, so that tasks that people keep, which are few, were well represented. An average over these tasks is therefore lower than one over all tasks. Tasks whose scores the author might have seen were left out.

| Tasks | Machines take, by the author | Machines take, by Fable | Machines take, by Opus | A task's distance from the author's share, Fable | A task's distance from the author's share, Opus |
|---|---|---|---|---|---|
| First 50, against run 2 | 83.0% | 60.7% | 58.8% | 24 points | 25 points |
| Other 30, against run 3 | 83.7% | 74.4% | 75.4% | 14 points | 15 points |

The author gave machines far more than the models did. The rules were then revised to state the author's assumptions for 2045 in full, and the distance fell.

## The author's choices between two readings

The two models' readings of a task, with their levels and reasons, were shown side by side. The models were not named, and their order was mixed. The author chose the reading nearer to the author's own.

**First reading, December 19.** The 20 tasks were those of run 5 on which the models were furthest apart in 2035, by 36 points or more. The author chose Fable's reading on 12 and Astra's on 8, and the reading that gives machines more on 16. Machines take 62.4% of the work by the readings chosen, 52.5% by Fable's, and 46.5% by Astra's.

**Second reading, December 21.** This one was about friction alone. The 20 tasks were those of run 6 on which the models differed most at friction in 2035. The author chose Fable's reading on 12 and Astra's on 8, and the reading that keeps more for people at friction on 14. Machines take 44.5% of the work by the readings chosen, 37.2% by Fable's, and 59.9% by Astra's.

## Trials after the changes

After each reading both models scored the same 20 tasks again under the changed rules. A new run went ahead only if they came close to the author's choices.

| Trial | Limit | Fable | Astra |
|---|---|---|---|
| Before run 6 | A share 30 or more points from the author's choice on at most 5 of 20 tasks | 3 | 3 |
| Before run 7, first trial | A friction level other than the author's choice on at most 6 of 20 tasks | 10 | 9 |
| Before run 7, second trial | A friction level other than the author's choice on at most 6 of 20 tasks | 2 | 2 |

The limit on shares held for the two trials before run 7 as well, and both models met it each time.

The first of those trials missed the limit on friction, and the author adopted four additions. They say that two small slices together are a small slice, that an act reserved by a rule includes the planning that goes with it, how to score work done by the person who must also sign, and which tasks a machine can take over as they stand where competition is weak.

The additions took examples from those 20 tasks, so the second trial shows only that the models follow the examples. Run 7 then put the rules to 300 new tasks.

## A side test

In run 2, Fable also scored 20 general statements, such as greeting customers, in six jobs each. The share that machines take ranged over 32 points from job to job on average. The scorer therefore reads a task through the job in which it is done.

## What these reviews can show

The 120 tasks that the author read are under 1% of the catalog. They helped to shape the rules, so they are not an independent check of the final scores. The 40 were chosen because the models disagreed on them.

The author did not review the final scores one by one. Two models may also share the same errors, so their agreement is no proof that they are right. The scores and reasons in [Appendix C](../appendix-c-scores) allow anyone to draw a random sample and judge it.

The first three runs also scored 200 tasks that had been picked by occupation for another purpose. They are left out of the files and figures here.
