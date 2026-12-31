# A gate and four fences

This repository holds the method, scoring rules, scores, tests, and code behind the paper *A gate and four fences: which work people keep once machines can do it*, by Laurence Holt.

The paper asks how much of today's work will pass to machines, and what will hold the rest back. Each core task in O\*NET, the US government's catalog of work, meets a gate and then four fences. Work that passes them all goes to machines. Work that the gate or a fence holds stays with people.

The paper is here as a [PDF](paper/paper.pdf) and as a [plain page](paper/paper.md).

## Main results

| | First date | Second date |
|---|---|---|
| What defines the date | Machines can do nearly all screen-based cognitive work | Machines can do all physical work as well |
| The year we assume | 2035 | 2045 |
| What we assume about machines | On a screen they do better than capable people wherever results can be measured, at a small fraction of a wage. Robots work reliably in factories and warehouses, vehicles drive themselves on public roads, and robots elsewhere are at an early stage. | They have been able to do all work for some years, far better than people wherever results can be measured, and at a small fraction of a wage. |
| What we assume about trust, rules, and organizations | The record of machines at work is short, today's rules are largely in force, and many organizations have still to change. | Trust keeps work for people only where results are hard to measure. Few rules still require a person, chiefly in health care and special education. Slowness to change alone keeps no work for people. |
| Share of the work in the average task that passes to machines | 51% | 95% |
| Share of the work in the average US job that passes to machines | 50% | 96% |
| What holds most of the rest for people | The capability gap and friction | The gate, price, and friction |

Seven roles stand out at the second date: playing sport; performing; leading worship; making art and craft; raising the young, teaching, and coaching; caring for others; and taking part in governing and community life. People keep about 16% of the work in the average task of these roles, and 2% elsewhere. Each of the seven stays above the other kinds of work, taken together, in all the tests that [Appendix C](appendix-c-scores/README.md#the-seven-roles) puts them to.

The years are assumptions, and either may be wrong. A reader who expects a milestone in another year can move the date and keep the share, if the same assumptions hold.

The shares also depend on how the scores are counted. A score of none counts as zero, although it can mean anything up to about a twentieth of the work. If each score of none kept 1% of the work for people, machines would take 91% at the second date in place of 95%. [Appendix C](appendix-c-scores/README.md#how-far-the-results-depend-on-the-choices-made) gives this test and others.

The two rows of shares differ in what they count. The first counts every task once, however long it takes and however many people do it. The second averages the tasks in each occupation and then weights the occupations by US employment in May 2025. If the tasks were also weighted by the time that each takes, as Claude has estimated it, the second row would read 48 and 95%. [Appendix C](appendix-c-scores/README.md#the-weight-of-each-task) gives these weights and others.

Both rows give shares of today's work. Neither forecasts how many people will have jobs, which also depends on demand and on work that does not exist yet.

## The method in five steps

1. Take one task and name its buyer, the person or organization that the task is done for and that would choose between a person and a machine.
2. Fix a date, and state what machines can do by then and at what cost.
3. Take the gate and the four fences in order, and at each ask how much of the work still left stays with people.
4. Give each answer a level: none (under about one in twenty), a small slice (up to a quarter), about half (a quarter to three-quarters), most (over three-quarters), or all. A level above none needs a reason that can be stated as a fact about the work.
5. Count the levels as 0, 15, 50, 85, and 100%, and multiply what passes. The product is the share that machines take.

| Step | The question |
|---|---|
| Gate | Is a person the whole point of the task for the buyer? |
| Capability gap | Is a capable person still better at the work, or cheaper? |
| Trust | Does the buyer believe that a person does it better, more safely, or more fairly, although the machine is at least as good? |
| Friction | (i) Does a rule require a person? (ii) Must an organization first reorganize? Either or both may apply. |
| Price | Do some buyers pay more for a person, although they know that the machine is as good and are free to choose it? |

A family doctor's diagnosis in 2035 shows the arithmetic. The gate keeps none of the work, the capability gap and trust each keep a small slice, friction keeps most, and price keeps a small slice. Machines take 0.85 × 0.85 × 0.15 × 0.85 of the work, or 9%.

## Contents

| Folder | What it holds |
|---|---|
| [paper](paper) | The paper, its two figures, its references, and every number that it draws from the scores |
| [appendix-a-method](appendix-a-method) | The full method, with the assumptions for both dates and the evidence for them |
| [appendix-b-scoring-rules](appendix-b-scoring-rules) | The written rules that the AI models scored by |
| [appendix-c-scores](appendix-c-scores) | Both models' scores and reasons for all 14,071 tasks, the results by task, occupation, and kind of work, and how far they depend on the choices made |
| [appendix-d-tests-and-reviews](appendix-d-tests-and-reviews) | Seven test runs of the rules, a first scoring of the whole catalog, and the author's own scores and choices |
| [appendix-e-code](appendix-e-code) | The programs that produce every result and figure, and that can score new tasks |

A reader who wants one job can open [occupations.csv](appendix-c-scores/occupations.csv), which GitHub shows as a table that can be searched. The scores of single tasks are in [scores.csv](appendix-c-scores/scores.csv). That file is too large for GitHub to show as a table and is best downloaded.

## Who did what

The author developed the framework in discussion with Claude (Anthropic), set the assumptions, approved every change to the rules, and takes full responsibility for the content of the paper. Claude Fable 5.2 (Anthropic) and GPT-6.3 Astra (OpenAI) scored the tasks, separately and to the same rules. At the author's direction, Claude models helped with the rules, wrote the code, searched the literature, checked the references, and drafted the text.

The author did not review the final scores one by one. In the course of the tests the author scored 80 tasks by hand and chose between two models' unlabeled readings of 40 others. [Appendix D](appendix-d-tests-and-reviews) gives all 120.

## Testing or changing the results

Everything here can be worked out again without calling an AI model. A reader who disagrees with a score, a level's value, or an assumption can change it and run the programs in [Appendix E](appendix-e-code) to see what follows. The same programs show each request that the models received in full, rules included.

## Licenses and citation

[LICENSE.md](LICENSE.md) gives the terms, and [CITATION.cff](CITATION.cff) the form of citation.

This repository includes information from the O\*NET 31.0 Database by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA). Used under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license. O\*NET® is a trademark of USDOL/ETA. We have modified all or some of this information. USDOL/ETA has not approved, endorsed, or tested these modifications.

The employment figures come from the U.S. Bureau of Labor Statistics. BLS.gov cannot vouch for the data or analyses derived from these data after the data have been retrieved from BLS.gov.
