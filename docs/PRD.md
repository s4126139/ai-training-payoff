# Project plan: Does AI training pay off for a bank?

Here, "AI training" means teaching staff to use AI tools. Reference codes such as (I1) point to [evidence.md](evidence.md), which lists the source, link, and caveat for every number.

## 1. Summary

**The question:** Does AI training pay off for a bank?

**The answer:** Not proven. It depends on one thing: how much time training really saves. To break even, each trained person would need to save about 47 extra minutes a week. Three studies give four estimates, and they disagree:

- **None**, in a randomized trial with teachers in Peru (I3).
- **About 10 minutes**, among UK civil servants (I1). This is the only estimate with a printed number that adjusts for prior AI use.
- **About 45 minutes**, in an international survey, after adjusting for other factors. That is close to break-even. We read it from a chart, because the report prints no number (I17).
- **About 200 minutes**, in the same survey, as a raw difference between trained and untrained people (I16).

Our base case uses the 10 minutes. It returns about $0.21 for each $1 spent. The raw survey difference returns about $4.27.

**The recommendation:** Do not decide from published studies. Run a pilot that chooses at random who is trained first and who is trained later. That is both a start and a test.

"Not proven" is not the same as "does not work". We put no money value on gains other than time, such as better prompts (C3) and more confidence (C4).

## 2. The problem

Teaching one employee to use AI costs a bank about $1,358. We found no clear proof that the bank earns this back in the first year. One study found no time saved. Another found a large gain. So should the bank train everyone now, or test first?

- **Cost:** $1,358 is our base case for one trained person, including paid learning time.
- **Scarce training:** 3.9% of US job ads for the roles most exposed to AI mention training of any kind, against 10.1% for the least exposed. Retail and sales jobs are excluded (P1).
- **Smaller budgets:** average training spend per employee fell from $1,254 in 2024 to $846 in 2025. The two years cover different organizations (P2).

## 3. Goals

| Goal | How we know it worked |
| --- | --- |
| A non-technical reader gets the answer fast | The answer appears on the first screen, the first slide, and the first paragraph of the memo |
| Every number can be checked | Each figure is in `evidence.md` or `outputs/results.json` |
| The limits are as easy to find as the answer | Limits sit beside the result rather than solely at the end |
| Anyone can repeat the work | The steps in the README rebuild every result |

**Not goals**

- Recommending which role to train first. No source shows which roles benefit most from training.
- Predicting job losses.
- Advising a specific, named bank.

## 4. Method

### The calculation, per trained person, first year

- **Benefit** = minutes saved per week ÷ 60 x weeks worked x hourly cost x share of saved time put to work (F1, F2)
- **Cost** = course hours x (hourly cost + cost of providing an hour of learning) + AI tool license (F3)
- **Back per $1** = benefit ÷ cost (F4)
- **Break-even** = the minutes saved per week at which benefit equals cost (F6)

Only first-year benefits count, which is a cautious rule (F9).

### The inputs

| Input | Base | Other sourced settings |
| --- | --- | --- |
| Extra minutes saved per week | 10 (I1) | 0 (I3), 7.6 and 12.4 (I2), 45 (I17), about 200 (I16) |
| Weeks worked in a year | 47 (I4) | None |
| Full cost of an hour of work | $74.05 (I5) | None |
| Share of saved time put to work | 50% (I6) | 72% (I7) |
| Course hours | 7 (I8) | 3 (I9), 10 (I10), 20 (I11) |
| Cost of providing an hour of learning | $120 (I12) | $50.66 (I13) |
| AI tool license per year | $0 (I14) | $360 (I15) |

Five of the seven inputs have other published values. `evidence.md` explains how we chose the base case.

The benefit and the cost come from different training programs. The Home Office does not say how long its training was or what it cost, so we price a 7-hour course. In the base case, the 10 minutes would pay for a course of about 1.5 hours (F6).

### How we test it

First, we change one input at a time to another sourced value (F7). Next, we test all 192 combinations of those values (F8).

| Case | Back per $1 | Break-even minutes a week |
| --- | --- | --- |
| Base case, about 10 minutes saved | $0.21 | 46.8 |
| No time saved | $0.00 | 46.8 |
| About 45 minutes saved | About $0.96 | 46.8 |
| About 200 minutes saved | $4.27 | 46.8 |
| 3-hour course, other inputs at base | $0.50 | 20.1 |

- **With 0 to 12.4 minutes saved,** 2 of 128 combinations pay back. Both need all of these together: a 3-hour course, 72% of saved time put to work, the lower learning cost, and no license fee.
- **With about 45 minutes,** 17 of 32 pay back.
- **With about 200 minutes,** all 32 pay back.

These counts are not probabilities, and no study has tested the combinations. They show that time saved decides the answer, which is why the bank should measure it.

### What the job data adds

These figures provide context. They do not estimate a financial return or rank who to train.

- **Job groups:** workers and pay in 22 groups, and the share of counted workers in roles rated "Very high" for AI exposure (D1, D2). The rating compares roles with each other. It does not mean job loss (D3).
- **Every role:** workers, pay, AI exposure category and expected job growth, in the words of the US Bureau of Labor Statistics (D1 to D4).

## 5. The interface

The tool is a single web page that opens in any browser. It requires no installation or login and works offline.

```text
+----------------------------------------------------------------+
|  Does AI training pay off for a bank?                          |
|  [ One-sentence answer that updates with the choices ]         |
|  Back per $1   |   Cost per person   |   Break-even minutes    |
+----------------------------------------------------------------+
|  CHOOSE THE EVIDENCE        |  WHAT CHANGES THE ANSWER         |
|  Time saved    ( ) ( ) ( )  |  Time saved against break-even   |
|  Course hours  ( ) ( ) ( )  |  One change at a time            |
|  Each choice shows its      |                                  |
|  source.        [Reset]     |                                  |
+----------------------------------------------------------------+
|  JOB GROUPS: workers in roles with "Very high" AI exposure     |
+----------------------------------------------------------------+
|  LOOK UP A ROLE: workers, pay, AI exposure, expected growth    |
+----------------------------------------------------------------+
|  WHAT TO DO NEXT: the pilot  |  Limits  |  Sources             |
+----------------------------------------------------------------+
```

| ID | Requirement | Done when |
| --- | --- | --- |
| D-1 | The answer comes first | A reader sees the headline answer on a laptop without scrolling |
| D-2 | Choices are limited to sourced settings | There are no free sliders or typed numbers. Every option comes from `model_inputs.csv` |
| D-3 | Each choice shows its source | The source name and link appear beside each option or one click away |
| D-4 | Everything updates together | Changing one option updates the answer, cost, and break-even figure together |
| D-5 | Reset | One click restores the base case |
| D-6 | Matches the analysis | Every figure equals `results.json` for every combination of settings |
| D-7 | No ranking of who to train | Job groups and roles appear as facts, with the AI exposure warning beside them |
| D-8 | Plain English | No technical terms appear without an explanation |
| D-9 | Works for everyone | Usable on a phone and by keyboard. Color is never the only signal |

## 6. The pilot we recommend

1. Choose at random who is trained now and who is trained later (T1).
2. Check whether trained staff use the new skills within three months (T2).
3. Measure results from three months on (T3). Include time and quality. For example, the bank BBVA plans to measure customer satisfaction and how long internal processes take (T6).
4. Set the group size with a power calculation, using the bank's own data (T4, T5). This is a check of how many people are needed to detect a real effect. We do not give a number, because it depends on that data.

For scale, BBVA has registered a trial with about 350 people in each group (T6). Training 350 people at our base-case cost would be about $475,000 (T8). Both are examples, not targets.

## 7. Deliverables

| Item | What it contains |
| --- | --- |
| Dashboard | The web page in section 5 |
| Executive memo | The answer, reasoning, pilot design, and limits, in Word and PDF |
| Slide deck | The same story in PowerPoint with speaker notes. Every slide title states a takeaway |
| GitHub repository | Plain-English README, cleaned data, SQL, Python and evidence register |

**Five SQL questions, from simple to advanced**

1. Which roles employ the most people, and what do they earn?
2. Which roles have "Very high" AI exposure and are also expected to decline?
3. Which job groups have the most workers in roles rated "Very high" for AI exposure?
4. How many workers fall into each combination of AI exposure and expected growth?
5. What are the largest roles in each job group?

**Tools:** SQLite (a lightweight database), Python with pandas (for data analysis) and matplotlib (for charts), one HTML file for the dashboard, and `uv` (a tool for managing the Python setup).

### Checks before release

- Worker counts add up to the published industry total of 6,281,650 (D1).
- Combining data tables drops no roles and creates no duplicates.
- Every number entered by hand has a source.
- The dashboard, memo, and slides all match `results.json`.
- Every page and slide is checked by eye.

## 8. Risks and limits

| Risk | How we handle it |
| --- | --- |
| Studies disagree on time saved | Show every estimate beside the result, and recommend a pilot |
| Most estimates show a link rather than proof of cause | Say so beside the result, and show the randomized trial (I3) |
| None of the time estimates comes from a study of bank staff alone | Say so, and recommend a pilot inside the bank |
| People reported their own time savings, in all the studies | Say so, and measure real process times in the pilot |
| The Home Office recommends more training (C2) | Disclose it and explain why we differ: it judged more than first-year money |
| Some sources have a commercial interest | Name who paid and test an alternative setting where one exists |
| Readers read "not proven" as "does not work" | Use the exact wording in section 1, and cite the UK public spending guidance that a low ratio is not a rejection by itself (F10) |
| Readers equate AI exposure with job loss | Repeat the Bureau of Labor Statistics warning beside every mention (D3) |

## 9. Use of AI

AI tools researched the topic, wrote the code and drafted the documents. The project owner chose the topic and required a source for every number.
