# Appendix C: the scores

This folder holds the scores that both AI models gave to all 14,071 core tasks of O\*NET 31.0, the reasons for them, and the results worked out from them. Claude Fable 5.2 (Anthropic) is called `fable` in the files, and GPT-6.3 Astra (OpenAI) `astra`.

| File | What it holds |
|---|---|
| [occupations.csv](occupations.csv) | The share that machines take in each of the 910 occupations, at both dates, and the number of employees |
| [occupation-groups.csv](occupation-groups.csv) | The same for the 22 major groups of occupations |
| [scores.csv](scores.csv) | One row for each task: both models' levels at both dates, and the results |
| [replies-2035.csv](replies-2035.csv) and [replies-2045.csv](replies-2045.csv) | One row for each task and model: everything that the model replied, with its reasons |
| [roles.csv](roles.csv) | What people keep in each of the seven roles, and outside them |
| [kinds-of-work.csv](kinds-of-work.csv) | The 32 kinds of work behind the roles, with their definitions |
| [kinds-by-task.csv](kinds-by-task.csv) | The kind that each of two sorting models gave to each task |
| [kinds-first-lists.csv](kinds-first-lists.csv) and [kinds-first-sorts.csv](kinds-first-sorts.csv) | The two lists of kinds that the final one was made from, and the 600 tasks sorted into them |
| [employment.csv](employment.csv) | The number of US employees under each occupation code in May 2025, as published |

GitHub shows the smaller files as tables that can be searched. The files scores.csv, replies-2035.csv, and replies-2045.csv are too large for that and are best downloaded.

## The levels

A level says how much of the work reaching the gate or a fence stays there with people.

| Level | Name | The share that it keeps for people | Counted as |
|---|---|---|---|
| 0 | None | Under about one in twenty | 0% |
| 1 | A small slice | Up to a quarter | 15% |
| 2 | About half | Between a quarter and three-quarters | 50% |
| 3 | Most | Over three-quarters | 85% |
| 4 | All | All, or all but a trace | 100% |

## From levels to results

A task starts with all of its work on the way to machines. The gate and each fence in turn keep their share of what reaches them. What is left after price is the share that machines take.

This is worked out for each model. The two models' figures are then averaged at each step, and the levels themselves are never averaged. A diagram drawn from the averages therefore ends at the same share as the tables show.

For 2045 one assumption is applied to both models' levels before the arithmetic. Inertia alone keeps no work for people at friction. [Appendix B](../appendix-b-scoring-rules) gives the reason and the effect. The columns `fable_2045_friction_used` and `astra_2045_friction_used` show the levels after it.

A task that either model set aside as upkeep is left out of every average. Such a task only keeps a worker up to date or qualified. There are 233 of them, which leaves 13,838.

The figure for an occupation, a group, or a role is the average of its tasks, and each task counts once.

## How far the results depend on the choices made

The results rest on choices about the value of each level, the weight of each task, and the order of the steps. The tables below change one choice at a time and leave the rest as they are. They give the share of the work that machines take. As scored, machines take 50.3% in 2035 and 94.7% in 2045, which the paper rounds to 50 and 95%.

### The value of each level

| What is changed | 2035 | 2045 |
|---|---|---|
| None counted as 1% | 48.5% | 90.3% |
| None counted as 2.5% | 45.8% | 84.0% |
| None counted as 5%, the top of its band | 41.7% | 74.3% |
| The three middle levels counted as 5, 25, and 75%, the low ends of their bands | 66.9% | 97.9% |
| The three middle levels counted as 25, 75, and 95%, the high ends of their bands | 37.0% | 91.7% |
| The three middle levels counted as 10, 50, and 90% | 52.5% | 96.1% |
| The three middle levels counted as 25, 50, and 75% | 45.8% | 92.0% |

The figure for 2045 is most sensitive to the value of none. About 93% of all the levels for that date are none, so even 1% kept at each would nearly double what people keep. The rules ask for none unless the scorer can state, as a fact about the work, a reason for people to keep some of it. That is why none is counted as zero.

### One step

| What is changed | 2035 | 2045 |
|---|---|---|
| The gate keeps nothing | 51.1% | 96.5% |
| The capability gap keeps nothing | 64.2% | 94.7% |
| Trust keeps nothing | 50.6% | 94.8% |
| Friction keeps nothing | 71.4% | 96.2% |
| Price keeps nothing | 52.2% | 96.3% |
| The capability gap and friction keep nothing | 92.8% | 96.2% |
| The capability gap is one level lower wherever it keeps anything | 58.1% | 94.7% |
| The capability gap is one level higher wherever it keeps anything | 40.9% | 94.7% |
| Friction is one level lower wherever it keeps anything | 64.8% | 96.2% |
| Friction is one level higher wherever it keeps anything | 30.4% | 91.3% |
| Inertia alone can keep work for people in 2045, as the models scored it | 50.3% | 94.3% |

The figure for 2035 depends most on friction and the capability gap. [Appendix B](../appendix-b-scoring-rules) describes the assumption in the last row.

### The weight of each task

| What is changed | 2035 | 2045 |
|---|---|---|
| Each occupation counts once, and its tasks count equally | 51.0% | 95.1% |
| Each occupation counts once, and its tasks are weighted by importance | 51.0% | 95.1% |
| Each occupation counts once, and its tasks are weighted by importance and by how many workers do them | 50.9% | 95.0% |
| Each occupation counts once, and its tasks are weighted by how often they are done | 51.0% | 94.6% |
| Each occupation is weighted by its employment, and its tasks count equally | 50.2% | 95.6% |

The ratings of tasks are O\*NET's own, and the employment figures are described below. Occupations without an employment figure are left out of the last row.

### One model alone

| What is changed | 2035 | 2045 |
|---|---|---|
| Only Fable's scores are used | 49.2% | 93.7% |
| Only Astra's scores are used | 51.3% | 95.7% |

### The order of the steps

Each step is scored on the work that reaches it, so the part that it accounts for depends on which steps come first. The share that machines take is the same in any order. This table therefore gives another measure: how much of the work that people keep each step accounts for. It uses the same levels throughout, although a model that met the steps in another order might give others.

| Step | 2035, in the paper's order | 2035, over all 120 orders | 2045, in the paper's order | 2045, over all 120 orders |
|---|---|---|---|---|
| Gate | 4.1% | 1.8 to 4.1% | 37.0% | 33.5 to 37.0% |
| Capability gap | 44.6% | 28.1 to 45.1% | 0.1% | 0.1% |
| Trust | 2.3% | 0.7 to 3.0% | 2.9% | 2.6 to 3.1% |
| Friction | 45.1% | 42.6 to 64.0% | 29.2% | 27.8 to 30.2% |
| Price | 4.0% | 4.0 to 8.7% | 30.8% | 30.8 to 34.9% |

In 2035 the capability gap and friction together account for at least 85% of what people keep in every order.

### The buyer

The rules leave the scorer to name the buyer. The two models name the same kind of buyer (outside the organization, inside it, or the public) on 90% of tasks. On the other 1,426 they name different kinds of buyer, and the average can then hide a wide gap between them.

Task T05274 is one of these. A music director meets soloists to prepare for a performance. Fable takes the buyer to be the concert audience and gives machines 15% of the work in 2045. Astra takes it to be the ensemble and gives them 85%. The average is 50%.

The columns `points_apart_2035` and `points_apart_2045` in scores.csv show the gap on every task. It is 30 points or more on 923 tasks in 2035 and on 116 in 2045.

## The columns of scores.csv

| Column | What it holds |
|---|---|
| `id` | The task's id in this study |
| `onet_soc`, `occupation`, `onet_task_id`, `task` | The occupation's code and title, and the task's number and statement, from O\*NET 31.0 |
| `importance`, `relevance` | O\*NET's own ratings of the task: importance from 1 to 5, and the percentage of workers who say that the task is part of their job |
| `times_a_year` | How often the task is done, worked out from O\*NET's seven frequency categories, counted as 1, 4, 24, 104, 250, 750, and 2,000 times a year |
| `fable_2035_gate` and the like | The level that a model gave at the gate or a fence for a date |
| `fable_2035_upkeep` and the like | 1 if the model set the task aside as upkeep |
| `fable_2035_friction_kind` and the like | What holds the work at friction: a rule, inertia, or both |
| `counted` | 1 if the task is counted in the averages. The results of the other tasks are left blank. |
| `after_gate_2035`, `after_gap_2035`, `after_trust_2035`, `after_friction_2035` | The share of the work still on its way to machines after each step, averaged over the two models. The same columns exist for 2045. |
| `machines_take_2035`, `machines_take_2045` | The share that machines take, averaged over the two models |
| `machines_take_2035_fable` and the like | The same share by one model's levels |
| `points_apart_2035`, `points_apart_2045` | The distance between the two models' shares, in percentage points |

## The columns of the replies

| Column | What it holds |
|---|---|
| `buyer`, `buyer_kind` | Whom the task is done for, and whether the buyer is outside the organization, inside it, or the public |
| `workers_people` | For a task done on or through other workers, the share of them who are still people, as a level from 0 to 4 |
| `gate_why`, `gap_why`, `trust_why`, `friction_why`, `price_why` | The reason for the level |
| `trust_backwards`, `friction_backwards`, `price_backwards` | 1 if the fence works in the machine's favor, as when buyers trust the machine more. The level is then 0, with one exception described below. |

## The reasons

The models had to give a reason for every level above none. The reasons are the models' own words, and they have not been checked for fact. They show why a model chose a level. They are not evidence for what they say, least of all about the law.

On T02037 (neurologists), for example, Fable writes that medical licensing law requires a licensed physician to perform a diagnosis personally. Some states also let nurse practitioners diagnose, as New York does under section 6902 of its Education Law.

The paper's estimate that about four-fifths of what the capability gap keeps in 2035 is physical work comes from a search of these reasons. It looks for whole words that point to physical work, such as robot, hands, and repair, or to people and workplaces, such as negotiate and relationship. The estimate is approximate. The lists of words are in [findings.py](../appendix-e-code/findings.py).

## Checks on the replies

Every task has a full set of levels from both models at both dates. Of the 58,480 levels above none, three came without a reason, all from Astra at price in 2045.

No task goes further to machines in 2035 than in 2045. The rules also ask that no level be lower in 2035 than in 2045 where any work reaches the step. Three of Astra's levels at price break that rule, and they change the average for 2035 by about a thousandth of a point.

For 2035 Fable gave 158 levels above none, on 86 tasks, at steps that no work reaches because the gate or an earlier fence keeps all of it. They have no effect on the shares.

On T06337 (personal financial advisors) Fable gave price a level for 2045 and also marked it as working in the machine's favor. The level counts.

## The kinds of work and the seven roles

The kinds were drawn up by AI models from the tasks themselves, and no model was shown a score.

1. Claude Opus 5.6 (list a) and Claude Sonnet 5.5 (list b) each read the same 600 tasks and sorted them into kinds of their own. The 600 were tasks of which people keep some of the work in 2045 by Fable's scores, the only full set at the time. They were all 268 of which people keep 45% or more, and 332 drawn at random from those of which they keep 20 to 45%.
2. Claude merged the two lists into 32 kinds and added a last one for tasks that fit none.
3. Claude Sonnet 5.5 (`sort_1`) and Claude Opus 5.6 (`sort_2`) sorted all 13,842 tasks that Fable had not set aside into those kinds. They chose the same kind for 91% of the tasks. Each sort counts for half in the results.

The author grouped 23 of the 32 kinds into the seven roles. That grouping is a matter of judgment, and the column `role` in kinds-of-work.csv can be changed.

The files roles.csv and kinds-of-work.csv list the kinds of work in each role. The last role, governing, justice, and community, is the most mixed. About two-fifths of what people keep in it is taking part in community and public events. The rest is divided between serving on boards and committees, and hearing complaints, judging, and settling disputes.

## Employment

The file employment.csv is used only to weight occupations by the number of people who work in them. Its figures are national estimates for May 2025 from the Occupational Employment and Wage Statistics survey of the U.S. Bureau of Labor Statistics. They come from the bureau's national table, downloaded from [bls.gov/oes](https://www.bls.gov/oes/) on December 29, 2026. BLS.gov cannot vouch for the data or analyses derived from these data after the data have been retrieved from BLS.gov.

The weighted share is worked out in two steps. The tasks in each occupation are averaged, each counting once, because O\*NET gives no shares of working time. The occupations are then averaged in proportion to their numbers of employees. The result is the share of the work in the average US employee's job that passes to machines. It does not say how many employees there will be, because the weights are the numbers for May 2025.

The survey covers wage and salary workers. It leaves out the self-employed, most farm workers, and people employed by private households, so occupations such as farmers, fine artists, and nannies weigh less than they should.

| Column | What it holds |
|---|---|
| `soc_code` | The first six digits of O\*NET's code for an occupation |
| `bls_code` | The code under which the survey gives its figure. It differs from the first where the survey gives one figure for several codes together. |
| `employment` | The number of employees, or blank for the occupations without a figure (see below) |

Several of O\*NET's occupations can share one figure, and each is then given an equal part of it. The column `employment` in occupations.csv holds that part. The file gives a figure for 909 of the 910 occupations, with 152.7 million employees. The survey has none for fishing and hunting workers, so that occupation is left out of the weighted figures.

The survey counts 155.5 million employees in all. Almost all of the others are in occupations with no core tasks in O\*NET, most of them groups such as "Production Workers, All Other".

## Source

The task statements, titles, codes, and ratings come from the O\*NET 31.0 Database by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA). Used under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license. O\*NET® is a trademark of USDOL/ETA. We have modified all or some of this information. USDOL/ETA has not approved, endorsed, or tested these modifications. The statements are used as published. The additions are the scores, the reasons, the kinds of work, and the results.
