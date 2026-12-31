# Appendix D: tests of the rules and the author's reviews

The scoring rules were tested on samples of tasks seven times, and then on the whole catalog, before the final scoring. In the course of the tests the author scored 80 tasks by hand and chose between two models' readings of 40 others. This page describes the tests, the reviews, and what changed in the rules after them.

| File | What it holds |
|---|---|
| [test-runs.csv](test-runs.csv) | The share that machines take in each test run, and what each step keeps for people |
| [agreement.csv](agreement.csv) | How far two scorings of the same tasks agree, for every pair of models and for each model against itself |
| [test-scores.csv](test-scores.csv) | Every level and reason given in the seven runs and in the trials |
| [first-full-scoring.csv](first-full-scoring.csv) | Both models' levels from the first scoring of the whole catalog |
| [hand-scores.csv](hand-scores.csv) | The 80 tasks scored by the author, with the two models' levels beside the author's |
| [blind-readings.csv](blind-readings.csv) | The 40 tasks of which the author chose between two readings, with both readings and the choice |
| [side-test.csv](side-test.csv) | Twenty general task statements, each scored in six jobs |
| [rules](rules) | The rules as they stood for each run |

The files test-scores.csv and first-full-scoring.csv are too large for GitHub to show as tables and are best downloaded.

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

## The first scoring of the whole catalog

Both models then scored all 14,071 core tasks by the rules of run 7, Fable on December 22 and Astra by December 28. Machines took 50.3% of the work in the average task in 2035 and 94.3% in 2045.

The scores brought out a point that those rules had left open. For 2045 they said that inertia, the slowness of organizations to change, keeps no work for people in private firms that face competition. They set no level for employers that face weak competition, such as government, public schools, and health care. Fable kept a small slice for people through inertia alone on 856 tasks, and Astra on 54.

The author settled the point. By 2045 inertia keeps no work for people with any employer. Where no rule requires a person and no buyer asks for one, the workers themselves hand the task to a machine, because that saves them effort. A teacher who is free to let a machine grade homework does so.

The rules were changed to say this, and both models scored every task again for both dates, on December 30 and 31. That is the scoring that the paper uses. The rules have not changed since.

The two scorings also show how far a model repeats itself. The rules for 2035 were the same in both, apart from the passage on 2045 that they repeat.

| Model and date | Machines take, first scoring | Machines take, final scoring | Tasks on which the two are 30 or more points apart | Weighted kappa: gate | Capability gap | Trust | Friction | Price |
|---|---|---|---|---|---|---|---|---|
| Fable, 2035 | 49.2% | 50.0% | 2.5% | 0.89 | 0.95 | 0.87 | 0.88 | 0.85 |
| Astra, 2035 | 51.3% | 51.2% | 2.5% | 0.90 | 0.95 | 0.87 | 0.91 | 0.89 |
| Fable, 2045 | 92.9% | 94.8% | 0.3% | 0.90 | left out | 0.37 | 0.53 | 0.84 |
| Astra, 2045 | 95.6% | 95.9% | 0.2% | 0.90 | left out | 0.64 | 0.89 | 0.88 |

Fable's figure for friction in 2045 is low because the rule on inertia changed between the two scorings. It is 0.72 if the levels that the first scoring gave for inertia alone are read as none.

## What changed in the rules

- **Run 2.** The gate and the fences were scored in sequence, each on the work that reaches it. Run 1 had scored each fence as if it stood alone. Upkeep tasks were set aside, and the scorer recorded the kind of buyer and of friction.
- **Run 3.** The assumptions for 2045 were written out, after the author had scored 50 tasks by hand. "About half" was counted as 50%. The scorer estimated how many of the workers or counterparts in a task are still people.
- **Run 4.** The first rules for 2035 were added.
- **Run 5.** The rules took in four reviews of the evidence, on how organizations adopt AI, on rules that require a person, on what buyers pay for a person, and on the oversight of machines. They also gained assumptions for seven kinds of physical work.
- **Run 6.** Five changes followed the author's first blind reading. Inertia in 2035 came to depend on whether a machine could take over a task as it stands. Trust in 2035 was limited to health care, the care of children, finance, and justice. The rules on physical work named drones, machine vision, and bench work. Each task was to be scored on its own. The capability gap came to cover human counterparts who share more with a person they know.
- **Run 7.** Three changes followed the second blind reading, all about friction in 2035. They set levels for what a named person must do, sign, or only answer for, for the supervision of workers who are still people, and for physical work in small firms. Four additions followed a trial, described below.
- **The final scoring.** One change followed the first scoring of the whole catalog. It says that inertia keeps no work for people in 2045 with any employer, as described above.

## Limits set in advance

Before run 5 the author approved three limits for the two models. Their results were to count as far apart if the gap broke a limit and was also clearly larger than each model's gap with itself. To measure the latter, each model scored 100 of the 300 tasks twice in runs 5 to 7.

| Measure | Limit | Run 5 | Run 6 | Run 7 | First full scoring | Final scoring |
|---|---|---|---|---|---|---|
| Points between the models' average shares, 2045 | at most 5 | 1.6 | 1.4 | 1.8 | 2.7 | 1.1 |
| Points between the models' average shares, 2035 | at most 5 | 2.8 | 2.9 | 2.9 | 2.0 | 1.2 |
| Tasks on which they are 30 or more points apart, 2045 | at most 10% | 0.7% | 1.4% | 0.7% | 0.9% | 0.7% |
| Tasks on which they are 30 or more points apart, 2035 | at most 10% | 11.1% | 5.8% | 8.5% | 6.7% | 6.5% |
| Lowest weighted kappa of the five steps, 2035 | at least 0.6 | 0.59 | 0.75 | 0.65 | 0.71 | 0.72 |
| Lowest weighted kappa of the gate, friction, and price, 2045 | at least 0.6 | 0.61 | 0.67 | 0.63 | 0.51 | 0.72 |
| Weighted kappa for trust, 2045 | at least 0.6 | −0.01 | 0.67 | 0.28 | 0.32 | 0.26 |

Weighted kappa measures agreement beyond chance, and 1 is full agreement. The weights here are quadratic, so a disagreement by two levels counts four times as much as one by a single level. The capability gap is left out for 2045, because it keeps nothing at that date for almost every task.

Run 5 missed three limits. In 2035 the models were far apart on too many tasks, and kappa for trust was too low. In 2045 kappa for trust was too low as well. The blind readings and the changes above followed. Runs 6 and 7 were within the limits. In the first full scoring kappa at friction in 2045 was 0.51, below the limit, because the models had read the open point on inertia differently. With that point settled it is 0.79 in the final scoring.

Kappa for trust in 2045 is below 0.6 in run 7 and on all tasks too, because the models seldom agree on where trust still keeps work for people at that date. Of the 13,836 tasks, Fable finds that it does on 53, and Astra on 148. Either model does on 174, and both on 27.

The low figure in run 7 did not count against the limit. A gap counted only if it was also clearly larger than each model's gap with itself, and here it was not. When Fable scored a third of the tasks of run 7 twice, its two scorings agreed on trust no better than Fable and Astra did, with a kappa of −0.01 against 0.28. Astra's two scorings of the same tasks agreed better, with a kappa of 0.66.

Agreement on trust in 2045 remains weak all the same. It matters little to the averages, because trust holds 2% of what people keep at that date. It matters to anyone who uses the score of a single task.

Linear weights count a disagreement by two levels twice as much as one by a single level, and most of the figures are then lower. The table gives weighted kappa on all tasks in the final scoring.

| Step | 2035, quadratic weights | 2035, linear weights | 2045, quadratic weights | 2045, linear weights |
|---|---|---|---|---|
| Gate | 0.76 | 0.69 | 0.77 | 0.70 |
| Capability gap | 0.87 | 0.76 | left out | left out |
| Trust | 0.72 | 0.72 | 0.26 | 0.26 |
| Friction | 0.72 | 0.66 | 0.79 | 0.79 |
| Price | 0.75 | 0.66 | 0.72 | 0.72 |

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
