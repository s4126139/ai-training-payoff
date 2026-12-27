# Does AI training pay off for a bank?

**Live dashboard:** https://s4126139.github.io/ai-training-payoff/

## The problem

Teaching one employee to use AI costs a bank about $1,358. We found no clear proof that the bank earns this back in the first year. One study found no time saved. Another found a large gain. So should the bank train everyone now, or test first?

## The answer

Not proven. Training one person costs about $1,358. Published estimates put the first-year value of the time saved anywhere from $0 to about $5,795. The steps from time to dollars are [below](#the-evidence).

![Dashboard comparing the value of time saved with the cost of training](outputs/dashboard.png)

**Recommendation:** Run a randomized pilot before training everyone. Choose by chance who is trained first and who is trained later. That starts training and tests it at the same time.

This project calculates what AI training costs a fictional US bank for one employee and what it returns in the first year. "AI training" means teaching staff to use AI tools. The [evidence register](docs/evidence.md) lists the source of every number.

## The evidence

**Training one person costs about $1,358.** To compare time saved with that cost, we turn time into dollars.

**From minutes to dollars.** The method is standard: value saved hours at the full cost of labor to the employer, and count only the time put to work ([ROI Institute](https://roiinstitute.net/wp-content/uploads/2021/06/ROI-Basics-Second-Edition_ebook.pdf), [US Department of Health and Human Services](https://aspe.hhs.gov/sites/default/files/private/pdf/242926/HHS_RIAGuidance.pdf)). Our base case uses the UK Home Office estimate of about 10 extra minutes a week, because it is the only one with a printed number that adjusts for earlier AI use. That adds up to 7.8 hours over 47 weeks. We count half of that, 3.9 hours, as put to work. At $74.05 an hour, the value is $290. The 50% is a convention from Forrester, in a study paid for by Microsoft, so we also tested 72%.

**Four estimates, one cost.** Three studies give four estimates of the extra time saved. We turn each one into dollars for one trained person in the first year. One of the four covers the $1,358 cost.

| Study | Extra minutes a week | Value of the time saved | Compared with the $1,358 cost |
| --- | --- | ---: | --- |
| World Bank: randomized trial, teachers in Peru | None | $0 | Below |
| UK Home Office: survey of civil servants, adjusted for earlier AI use (base case) | About 10 | $290 | Below |
| LSE and Protiviti: international survey, adjusted, read from a chart because the report prints no number | About 45 | About $1,305 | Just below |
| Same survey, raw difference between trained and untrained staff | About 200 | About $5,795 | Above |

The adjusted survey estimate has a wide range, about $261 to $2,349 (approximate, read from a chart), which crosses the cost.

So the base case returns about $0.21 for each $1 spent, and the raw survey difference returns about $4.27. To cover the cost, each trained person would have to save about 47 extra minutes a week.

**Time saved matters most.** Five of the seven inputs have other published values. Changing any other input on its own does not make training pay back. The best alternative, a 3-hour course, returns about $0.50 for each $1.

**Combinations tell the same story.** At 0 to 12.4 minutes saved, 2 of 128 combinations pay back. At about 45 minutes, 17 of 32 do, and at about 200 minutes, all 32 do. These are counts, not probabilities.

**Scale of a pilot.** Setting the pilot size requires the bank's own data. For scale only, the bank BBVA has registered a trial that plans about 350 people per group. Training one group of that size would cost about $475,000 in our base case.

## What is in the project

| File | What it is |
| --- | --- |
| [Dashboard](outputs/dashboard.html) | Choose between published values and see the answer change. Download it and open it in any browser |
| [Executive memo](outputs/executive_memo.pdf) | The recommendation in two pages or less |
| [Slides](outputs/slides.pptx) | Seven slides and three backup slides, with speaker notes |
| [Evidence register](docs/evidence.md) | The source and limits of every formula and number |
| [Product requirements](docs/PRD.md) | The project plan |

## How it works

1. **Value the saved time.** Multiply the hours saved in a year by the cost of an hour of work. Count only the share put back into work.
2. **Add up the cost.** Add the cost of an hour of work to the cost of providing an hour of learning, then multiply by the course hours. Add the AI tool license if the bank must buy it.
3. **Compare them.** Divide the value by the cost. A result below $1 means training does not pay for itself in the first year.
4. **Test the result.** Replace one input at a time with another published value, then test every combination.

The method follows guidance from the ROI Institute, the UK Treasury and the US Government Accountability Office.

## What to keep in mind

- **The surveys show links, not proof.** People reported their own time in all three studies, and none covers only bank staff.
- **The 10 minutes are extra time.** They compare staff who put training into practice with staff who had the AI tool but did not. We count those 10 minutes for every trained person all year, even though the surveys ran for 16 weeks.
- **The benefit and the cost come from different training programs.** The Home Office does not report the length or cost of its training, so we price a 7-hour course. At 10 minutes a week, only a course of about 1.5 hours would break even.
- **Some gains have no money value here.** In the Peru trial, trained teachers wrote better prompts (instructions for the AI) and were better at judging when an AI answer was inadequate.
- **The Home Office itself recommends more structured training.** It looked at confidence, use and other goals. We ask only whether training pays back in the first year.
- **"Not proven" does not mean "does not work".** UK guidance for public spending says not to reject a proposal only because its return is less than a particular value. It also says proposals with a low return need rigorous scrutiny.
- **Some sources have a commercial interest.** Microsoft paid for the Forrester study behind the 50% figure for saved time put to work. The 7-hour course length comes from an estimate made with Coursera, which sells courses.
- **The project does not say who to train first.** No source we found shows which roles gain most. AI exposure by role appears as context only. The US Bureau of Labor Statistics warns: "Exposure does not imply job loss, productivity gains, automation probability, or wage effects."

## What we removed and why

The project owner asked for a source for every formula. That check found errors in an earlier version that ranked job roles and recommended who to train first. One key number had no source, and two AI scores built in different ways were subtracted from each other. We removed the ranking and rebuilt the project on published evidence. The earlier version is not in this repository. Every change is listed in the [evidence register](docs/evidence.md#what-we-removed-and-why).

## Run it yourself

You need [uv](https://docs.astral.sh/uv/), a free tool that installs Python and the required software. LibreOffice, a free office suite, is needed only for the PDF version of the memo.

```bash
uv sync
uv run python src/2_build_database.py
uv run python src/3_business_case.py
uv run python src/4_make_charts.py
uv run python src/5_build_dashboard.py
uv run python src/6_build_documents.py
```

Cleaned data is already included. Run step 1 only if you want to download fresh data. Instructions are at the top of `src/1_prepare_data.py`.

| Folder | Contents |
| --- | --- |
| `sql/` | Five questions answered in SQL (a language for querying databases), from simple to advanced |
| `src/` | Python steps, numbered in the order they run. `model.py` holds the calculation |
| `data/clean/` | Cleaned data. The [data dictionary](docs/data_dictionary.md) explains every column |
| `outputs/` | Dashboard, memo, slides, charts and result tables. `dashboard.png` is a screenshot taken by hand, so it does not update when you rerun the steps |

## Sources

The [evidence register](docs/evidence.md) gives the exact quote, page and limits for each source.

- **Extra time saved:** [UK Home Office](https://www.gov.uk/government/publications/m365-copilot-evaluation-report/m365-copilot-evaluation-report), 2026; [World Bank](https://documents1.worldbank.org/curated/en/099309210012625906/pdf/IDU-c261aadb-6c32-48af-a07c-9cff5e86c716.pdf), 2026; and [London School of Economics (LSE) and Protiviti](https://www.protiviti.com/sites/default/files/2026-11/lse-generational-surveyreport-bklt-1026-na-en-protiviti.pdf), 2026
- **Cost of an hour of work:** [US Bureau of Labor Statistics](https://www.bls.gov/news.release/ecec.t04.htm), September 2026
- **Share of saved time put to work:** [Forrester](https://tei.forrester.com/go/microsoft/M365Copilot/docs/TheTEIOfMicrosoft365Copilot.pdf), 2025, paid for by Microsoft; and the LSE and Protiviti survey above
- **Course length:** [World Economic Forum](https://www.weforum.org/publications/the-future-of-jobs-report-2027/3-skills-outlook), 2026, with Coursera; [BBVA trial record](https://www.socialscienceregistry.org/trials/19338), 2026; and the Forrester study above
- **Cost of providing learning:** [Association for Talent Development](https://assets.td.org/asset/5642a385-a10f-4d30-9c75-d0165cb6ad5f/192605-SOIR-2026-Report.pdf), 2026
- **AI tool license:** [Microsoft](https://www.microsoft.com/en-us/copilot/pricing/enterprise), read December 27, 2026
- **Workers, pay, AI exposure and job growth:** US Bureau of Labor Statistics, [pay and employment](https://www.bls.gov/oes/tables.htm), May 2025, and [exposure categories](https://www.bls.gov/emp/publications/ai-exposure-categories.htm), 2026

The dashboard font, Public Sans, is used under the [SIL Open Font License](src/assets/public-sans-LICENSE.txt).

## How AI was used

AI tools researched the topic, wrote the code and drafted the documents. The project owner chose the topic and required a source for every number.
