# Appendix C: the scores

This folder holds the scores that both AI models gave to all 14,071 core tasks of O\*NET 31.0, the reasons for them, and the results worked out from them. Claude Fable 5.2 (Anthropic) is called `fable` in the files, and GPT-6.3 Astra (OpenAI) `astra`.

| File | What it holds |
|---|---|
| [occupations.csv](occupations.csv) | The share that machines take in each of the 910 occupations, at both dates, and US employment in it |
| [occupation-groups.csv](occupation-groups.csv) | The same for the 22 major groups of occupations |
| [scores.csv](scores.csv) | One row for each task: both models' levels at both dates, and the results |
| [replies-2035.csv](replies-2035.csv) and [replies-2045.csv](replies-2045.csv) | One row for each task and model: everything that the model replied, with its reasons |
| [roles.csv](roles.csv) | What people keep in each of the seven roles, and outside them |
| [kinds-of-work.csv](kinds-of-work.csv) | The 32 kinds of work behind the roles, with their definitions |
| [kinds-by-task.csv](kinds-by-task.csv) | The kind that each of two sorting models gave to each task |
| [kinds-first-lists.csv](kinds-first-lists.csv) and [kinds-first-sorts.csv](kinds-first-sorts.csv) | The two lists of kinds that the final one was made from, and the 600 tasks sorted into them |
| [employment.csv](employment.csv) | US employment under each occupation code in May 2025, as published |
| [task-times.csv](task-times.csv) | Two estimates of the share of working time that each task takes |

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

A task that either model set aside as upkeep is left out of every average. Such a task only keeps a worker up to date or qualified. There are 235 of them, which leaves 13,836.

The figure for an occupation, a group, or a role is the average of its tasks, and each task counts once.

## How far the results depend on the choices made

The results rest on choices about the value of each level, the weight of each task, and the order of the steps. The tables below change one choice at a time and leave the rest as they are. Unless their headings say otherwise, they give the share of the work that machines take. As scored, machines take 50.6% in 2035 and 95.4% in 2045, which the paper rounds to 51 and 95%.

### The value of each level

| What is changed | 2035 | 2045 |
|---|---|---|
| None counted as 1% | 48.8% | 90.9% |
| None counted as 2.5% | 46.1% | 84.5% |
| None counted as 5%, the top of its band | 42.0% | 74.7% |
| The three middle levels counted as 5, 25, and 75%, the low ends of their bands | 67.2% | 98.2% |
| The three middle levels counted as 25, 75, and 95%, the high ends of their bands | 37.3% | 92.7% |
| The three middle levels counted as 10, 50, and 90% | 52.9% | 96.6% |
| The three middle levels counted as 25, 50, and 75% | 46.1% | 93.0% |

The figure for 2045 is most sensitive to the value of none. About 94% of all the levels for that date are none, so even 1% kept at each would nearly double what people keep. The rules ask for none unless the scorer can state, as a fact about the work, a reason for people to keep some of it. That is why none is counted as zero.

### The seven roles

The same seven roles come out on top in 2045 at every value of none, up to the top of its band. This table gives the share of the work in the average task that people keep in that year.

| Where the task lies | None counted as 0%, as in the paper | None counted as 1% | None counted as 2.5% | None counted as 5% |
|---|---|---|---|---|
| Performing and directing concerts, theater, and other live shows | 45.0% | 47.3% | 50.6% | 55.6% |
| Leading worship and ceremonies (weddings, funerals) | 24.5% | 27.8% | 32.4% | 39.5% |
| Playing sport and games | 20.3% | 23.7% | 28.5% | 36.1% |
| Making art and craft of one's own | 18.7% | 22.2% | 27.2% | 35.0% |
| Raising the young, teaching, and coaching | 16.3% | 19.7% | 24.5% | 32.1% |
| Governing, justice, and community | 15.8% | 19.3% | 24.3% | 32.2% |
| Caring for the old, the sick, and the troubled | 14.3% | 17.8% | 22.8% | 30.6% |
| The other nine kinds of work, taken together | 5.2% | 9.6% | 15.9% | 25.6% |
| None of the 32 kinds | 0.7% | 5.5% | 12.4% | 23.0% |

The seven also stay above the other kinds of work, taken together, by either model's scores alone, with each occupation counted once, and with occupations weighted by employment.

Two of the other nine kinds score as high as the roles. People keep 23% of the work in hosting and entertaining a crowd, and 22% in supervising students' or trainees' practice and research. Both are small, with 0.8% of the tasks between them and 4% of what people keep.

The seven roles' part of all that people keep depends far more on the value of none, because nearly four-fifths of the tasks lie outside them. It is 74% as the paper counts, and 45, 33, and 27% with none counted as 1, 2.5, and 5%. With occupations weighted by employment it is 66%.

### One step

| What is changed | 2035 | 2045 |
|---|---|---|
| The gate keeps nothing | 51.4% | 97.0% |
| The capability gap keeps nothing | 64.7% | 95.4% |
| Trust keeps nothing | 50.9% | 95.5% |
| Friction keeps nothing | 71.6% | 96.5% |
| Price keeps nothing | 52.5% | 96.9% |
| The capability gap and friction keep nothing | 93.0% | 96.5% |
| The capability gap is one level lower wherever it keeps anything | 58.5% | 95.4% |
| The capability gap is one level higher wherever it keeps anything | 41.3% | 95.3% |
| Friction is one level lower wherever it keeps anything | 65.1% | 96.5% |
| Friction is one level higher wherever it keeps anything | 30.5% | 92.8% |
| A rule and inertia, scored together as a small slice, keep two small slices | 49.8% | 95.4% |

The figure for 2035 depends most on friction and the capability gap.

These tests leave every other score as it is, although the models might have scored the later steps higher had more work reached them. Where a step keeps nothing, machines take more of some tasks in 2035 than the scores give them in 2045. That is so of 61 tasks when the capability gap keeps nothing, 189 when friction does not, and 620 when neither does. If it were ruled out, machines would take 64.6, 71.5, and 92.6% in 2035.

Where a rule and inertia each keep a small slice at friction, the scoring rules call the two together a small slice, although they would keep 27.75% one after the other. The scores do not show where that was so. The row on the two supposes it wherever a model put a small slice down to both, which is the most that it could matter.

### The weight of each task

| What is changed | 2035 | 2045 |
|---|---|---|
| Each occupation counts once, and its tasks count equally | 51.3% | 95.7% |
| Each occupation counts once, and its tasks are weighted by importance | 51.3% | 95.6% |
| Each occupation counts once, and its tasks are weighted by importance and by how many workers do them | 51.2% | 95.6% |
| Each occupation counts once, and its tasks are weighted by how often they are done | 51.4% | 95.3% |
| Each occupation counts once, and its tasks are weighted by how often they are done and by how many workers do them | 51.3% | 95.2% |
| Each occupation counts once, and its tasks are weighted by their time, as Claude estimates it | 49.5% | 95.1% |
| Each occupation counts once, and its tasks are weighted by their time, as estimated from O\*NET's ratings | 51.3% | 95.5% |
| Each occupation is weighted by its employment, and its tasks count equally | 50.5% | 96.1% |
| Each occupation is weighted by its employment, and its tasks by their time, as Claude estimates it | 48.1% | 95.5% |
| Each occupation is weighted by its employment, and its tasks by their time, as estimated from O\*NET's ratings | 50.5% | 96.0% |

Importance, how often a task is done, and how many workers do it are O\*NET's own ratings. The employment figures and the two estimates of time are described [below](#employment). The one occupation without an employment figure is left out of the last three rows.

O\*NET does not say how much time a task takes, so the paper counts the tasks of an occupation equally. Weighting them by Claude's estimate of their time lowers both of the paper's figures a little, from 50 and 96% of the average US job to 48 and 95%. A single occupation can move further. By that estimate the average occupation moves by 4.0 points in 2035 and by 0.8 in 2045. Of the three that the paper names, janitors go from 30.9 to 23.9% in 2035, cashiers from 62.0 to 58.9%, and customer service representatives from 90.2 to 82.0%. A janitor, by that estimate, spends about 70% of the time on floors, restrooms, and trash, and machines take less of that work in 2035 than of ordering supplies or reporting repairs.

### One model alone

| What is changed | 2035 | 2045 |
|---|---|---|
| Only Fable's scores are used | 50.0% | 94.8% |
| Only Astra's scores are used | 51.2% | 95.9% |

### The order of the steps

Each step is scored on the work that reaches it, so the part that it accounts for depends on which steps come first. The share that machines take is the same in any order. This table therefore gives another measure: how much of the work that people keep each step accounts for. It uses the same levels throughout, although a model that met the steps in another order might give others.

| Step | 2035, in the paper's order | 2035, over all 120 orders | 2045, in the paper's order | 2045, over all 120 orders |
|---|---|---|---|---|
| Gate | 3.8% | 1.7 to 3.8% | 39.0% | 35.8 to 39.0% |
| Capability gap | 44.9% | 28.5 to 45.4% | 0.1% | 0.1% |
| Trust | 2.3% | 0.7 to 3.0% | 2.2% | 2.0 to 2.3% |
| Friction | 45.1% | 42.6 to 63.8% | 25.1% | 23.8 to 25.7% |
| Price | 3.9% | 3.9 to 8.6% | 33.6% | 33.6 to 37.7% |

In 2035 the capability gap and friction together account for at least 85% of what people keep in every order.

### The buyer

The rules leave the scorer to name the buyer. The two models name the same kind of buyer (outside the organization, inside it, or the public) on 90% of tasks. On the other 1,438 they name different kinds of buyer, and the average can then hide a wide gap between them.

Task T05274 is one of these. A music director meets soloists to prepare for a performance. Fable takes the buyer to be the concert audience and the orchestra, and gives machines 15% of the work in 2045. Astra takes it to be the performing arts organization, and gives them 85%. The average is 50%.

The columns `points_apart_2035` and `points_apart_2045` in scores.csv show the gap on every task. It is 30 points or more on 895 tasks in 2035 and on 97 in 2045.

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
| `trust_backwards`, `friction_backwards`, `price_backwards` | 1 if the fence works in the machine's favor, as when buyers trust the machine more. The level is then 0. |

## The reasons

The models had to give a reason for every level above none. The reasons are the models' own words, and they have not been checked for fact. They show why a model chose a level. They are not evidence for what they say, least of all about the law.

On T02037 (neurologists), for example, Fable writes that medical licensing requires a licensed physician to perform a diagnosis personally. Some states also let nurse practitioners diagnose, as New York does under section 6902 of its Education Law.

The paper's estimate that about four-fifths of what the capability gap keeps in 2035 is physical work comes from a search of these reasons. It looks for whole words that point to physical work, such as robot, hands, and repair, or to people and workplaces, such as negotiate and relationship. The estimate is approximate. The lists of words are in [findings.py](../appendix-e-code/findings.py).

## Checks on the replies

Every task has a full set of levels from both models at both dates. Of the 55,782 levels above none, two came without a reason. They are Fable's for trust in 2035 on T13542 (urologists who train staff) and Astra's for price in 2045 on T03072 (childcare workers who organize outings).

No task goes further to machines in 2035 than in 2045. The rules also ask that no level be lower in 2035 than in 2045 where any work reaches the step. One level breaks that rule, Astra's for price on T09289 (gambling dealers), and it changes the average for 2035 by less than a thousandth of a point.

For 2035 the models gave 147 levels above none, on 78 tasks, at steps that no work reaches because the gate or an earlier fence keeps all of it. All but one of these levels are Fable's. They have no effect on the shares.

In 2045 friction keeps a small slice wherever it keeps anything, with two exceptions, on which Fable has it keep about half. They are two tasks of chief executives, T05578 (attending municipal councils) and T06158 (serving on boards).

The rules for 2045 ask for none at the capability gap unless the scorer can name a specific reason why a task would still be beyond machines or cost more by machine. Fable named one, and kept a small slice for people, on seven tasks: T01323 and T10598 (sociologists), T05469 and T09293 (anthropologists and archeologists), T11233 (college teachers of anthropology and archeology), T11283 (intelligence analysts), and T11867 (detectives and criminal investigators).

## The kinds of work and the seven roles

The kinds were drawn up by AI models from the tasks themselves, and no model was shown a score.

1. Claude Opus 5.6 (list a) and Claude Sonnet 5.5 (list b) each read the same 600 tasks and sorted them into kinds of their own. The 600 were tasks of which people keep some of the work in 2045 by Fable's scores in the first scoring of the whole catalog ([Appendix D](../appendix-d-tests-and-reviews)), the only full set at the time. They were all 268 of which people keep 45% or more, and 332 drawn at random from those of which they keep 20 to 45%.
2. Claude merged the two lists into 32 kinds and added a last one for tasks that fit none.
3. Claude Sonnet 5.5 (`sort_1`) and Claude Opus 5.6 (`sort_2`) sorted 13,843 tasks into those kinds, among them every task that is counted. They chose the same kind for 91% of the tasks. Each sort counts for half in the results.

The author grouped 23 of the 32 kinds into the seven roles. That grouping is a matter of judgment, and the column `role` in kinds-of-work.csv can be changed.

The files roles.csv and kinds-of-work.csv list the kinds of work in each role. The last role, governing, justice, and community, is the most mixed. About two-fifths of what people keep in it is taking part in community and public events. The rest is divided between serving on boards and committees, and hearing complaints, judging, and settling disputes.

## Employment

The file employment.csv is used only to weight occupations by the number of jobs in them. Its figures are national estimates for May 2025 from the Occupational Employment and Wage Statistics survey of the U.S. Bureau of Labor Statistics. They come from the bureau's national table, downloaded from [bls.gov/oes](https://www.bls.gov/oes/) on December 29, 2026. BLS.gov cannot vouch for the data or analyses derived from these data after the data have been retrieved from BLS.gov.

The weighted share is worked out in two steps. The tasks in each occupation are averaged, each counting once, because O\*NET gives no shares of working time. The occupations are then averaged in proportion to their employment. The result is the share of the work in the average US job that passes to machines. It does not say how many jobs there will be, because the weights are the numbers for May 2025.

The survey counts wage and salary jobs, so a person with two of them is counted twice. It leaves out the self-employed, most farm workers, and people employed by private households, so occupations such as farmers, fine artists, and nannies weigh less than they should.

| Column | What it holds |
|---|---|
| `soc_code` | The first six digits of O\*NET's code for an occupation |
| `bls_code` | The code under which the survey gives its figure. It differs from the first where the survey gives one figure for several codes together. |
| `employment` | The number of jobs, or blank for the occupations without a figure (see below) |

Several of O\*NET's occupations can share one figure, and each is then given an equal part of it. The column `employment` in occupations.csv holds that part. The file gives a figure for 909 of the 910 occupations, with 152.7 million jobs. The survey has none for fishing and hunting workers, so that occupation is left out of the weighted figures.

The survey counts 155.5 million jobs in all. Almost all of the others are in occupations with no core tasks in O\*NET, most of them groups such as "Production Workers, All Other".

## Task times

The file task-times.csv is used only to weight tasks by the time that they take. It holds two estimates.

| Column | What it holds |
|---|---|
| `id` | The task's id in this study |
| `time_share_claude` | Claude's estimate of the share of an occupation's working time that the task takes |
| `time_share_onet` | The share of the time spent on the occupation's core tasks that the task takes, worked out from O\*NET's ratings |

The first estimate comes from the data that Anthropic released with [What work can robots do?](https://www.anthropic.com/research/what-work-can-robots-do) by Russell Legate-Yang and Maxim Massenkoff (September 30, 2026), in the [Anthropic Economic Index](https://huggingface.co/datasets/Anthropic/EconomicIndex). It is used under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license. It was made for the tasks of O\*NET 29.3 and is matched here by the numbers of the occupation and the task. The 59 tasks without a match are blank, and they are left out of the rows that use it.

The second follows a [method of the UK's Office for National Statistics](https://www.ons.gov.uk/economy/environmentalaccounts/articles/developingamethodformeasuringtimespentongreentasks/march2022). O\*NET gives the percentage of workers who do a task at each of seven frequencies, from once a year or less to hourly or more. The method gives these the weights 0.02, 0.03, 0.06, 0.08, 0.10, 0.13, and 0.16, adds up the weighted percentages, and multiplies the sum by the percentage of workers who say that the task is part of their job. The office calls its weights "fairly arbitrary". The result mostly reflects how often a task is done, and says little about how long it takes each time.

## Source

The task statements, titles, codes, and ratings come from the O\*NET 31.0 Database by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA). Used under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license. O\*NET® is a trademark of USDOL/ETA. We have modified all or some of this information. USDOL/ETA has not approved, endorsed, or tested these modifications. The statements are used as published. The additions are the scores, the reasons, the kinds of work, and the results.
