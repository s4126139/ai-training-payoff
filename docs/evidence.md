# Evidence register

This file lists every formula, input, rule, and quoted fact used in this project. If something is not listed here, it should not appear in the dashboard, memo, or slides.

- All numbers are stored in `data/clean/model_inputs.csv` and `data/clean/cited_facts.csv`. Each code in the `source_id` column (such as `I1`) points to an entry below.
- Every link was opened on December 27, 2026. The [last section](#links-that-need-care) flags links that require extra care.

**Types of evidence**

| Type | Meaning |
| --- | --- |
| Measured | Reported by a study, survey, or trial record. The caveat notes when a figure is an estimate or a plan |
| Official statistic | Published by a government statistics office |
| Standard method | Defined by a recognized guide or textbook-style source |
| Convention | A common choice in the field rather than a direct measurement |
| Our arithmetic | Simple calculations on sourced numbers, shown in full |

## How strong is the evidence?

The answer depends mostly on one input: how much time training saves. Three studies give four estimates, and they disagree.

| Estimate | Extra time saved | Back per $1, other inputs at base |
| --- | --- | --- |
| Randomized trial, teachers in Peru (I3) | None | $0.00 |
| UK civil servants, adjusted for prior AI use (I1) | About 10 minutes a week | $0.21 |
| International survey, adjusted, read from a chart (I17) | About 45 minutes a week | About $0.96 |
| International survey, raw difference, same survey (I16) | About 200 minutes a week | About $4.27 |

Break-even in the base case is about 47 minutes a week. All of these figures are self-reported. None comes from a study of bank staff alone.

## How we chose the base case

- **Time saved:** the Home Office figure (I1). It is the only estimate with a printed number that adjusts for how much people used AI before. The adjusted figure of about 45 minutes (I17) would bring the result close to break-even.
- **Share of time put to work and cost of an hour of learning:** the more cautious of the two published values. The ROI Institute advises: "When analyzing data, select the most conservative alternative for calculations." ([Application Guide](https://roiinstitute.net/wp-content/uploads/2026/01/Application-Guide.pdf), Guiding Principle 4, page 21).
- **Course length:** the beginner level (I8). This is not the most cautious value. Longer courses cost more (I10, I11).
- **AI tool license:** $0, to match the Home Office figure, because those staff already had the tool (I14). This is not the most cautious value either.
- **Weeks worked and hourly cost:** only one published value each.

---

## Formulas

### F1. Value of saved time = hours saved x full hourly cost

- **Quote:** "convert time to monetary value by multiplying hourly salary plus the percentage of additional value for employee benefits"
- **Source:** ROI Institute and ATD Press, [ROI Basics, second edition](https://roiinstitute.net/wp-content/uploads/2021/06/ROI-Basics-Second-Edition_ebook.pdf), 2019, chapter 5, page 118
- **Covers:** Workplace training programs
- **Caveat:** Gains other than time are not valued here. See C3 and C4
- **Type:** Standard method

### F2. Count only the time that is put to work

- **Quote:** "the time savings is only realized when the amount of time saved is actually used for productive work"
- **Source:** Same page as F1
- **Covers:** Workplace training programs
- **Caveat:** The book states the rule without giving a percentage. See I6 and I7 for the percentages used
- **Type:** Standard method

Together, F1 and F2 give the benefit formula:

> benefit = minutes saved per week ÷ 60 x weeks worked x hourly cost x share used

Two other sources support it. A US government guide values paid work time the same way (F11), and a published business case uses the same calculation (F12).

**Where each step comes from**

| Step | Basis |
| --- | --- |
| Hours saved x hourly cost, with benefits included | ROI Institute method (F1), supported by F11 |
| Count only the time put to work | ROI Institute method (F2) |
| Use 50% as that share | Forrester's convention, not a measurement (I6). We also test 72% (I7) |
| Hourly cost of $74.05 | US Bureau of Labor Statistics average (I5). Using one average for every trained person is our choice |
| Minutes ÷ 60 | Our arithmetic |
| 47 weeks a year | Our arithmetic, from the Home Office's 5 weeks of leave (I4) |
| The same weekly saving in all 47 weeks | Our assumption. The surveys ran for 16 weeks (I1) |

### F3. Cost = the program plus the time people spend learning

- **Quote:** The cost list includes "Salaries plus benefits" of the participants "for the time they are involved in the program"
- **Source:** ROI Institute, [Application Guide](https://roiinstitute.net/wp-content/uploads/2026/01/Application-Guide.pdf), 2024, page 21
- **Covers:** Workplace training programs
- **Caveat:** Program evaluation costs are also listed in the guide, though we exclude them
- **Type:** Standard method

> cost = course hours x (hourly cost + learning cost per hour) + license per year

Paid learning time is not counted twice. The learning cost in I12 "does not include the cost of the learner's travel or lost work time" (ATD, page 13).

### F4. Back per $1 = benefit ÷ cost

- **Quote:** "The benefit-cost ratio is the program benefits divided by cost." The worked example reads: "For every dollar invested, there is $1.96 in benefits."
- **Source:** ROI Institute, [Application Guide](https://roiinstitute.net/wp-content/uploads/2026/01/Application-Guide.pdf), 2024, page 22
- **Covers:** Workplace training programs
- **Caveat:** This is the amount that comes back before subtracting the cost. Below $1 means a loss in the period counted
- **Type:** Standard method

### F5. Return on investment (ROI) % = (benefit − cost) ÷ cost x 100

- **Formula in the guide:** net program benefits divided by program costs, times 100. "The net benefits are the program benefits minus the costs."
- **Source:** Same page as F4
- **Covers:** Workplace training programs
- **Caveat:** A result of −100% means the program returned nothing
- **Type:** Standard method

### F6. Break-even = the value where benefit equals cost

- **Quote:** "A switching value is the value that a key variable would need to change to such that an option stops representing value for money."
- **Source:** HM Treasury, UK, [The Green Book](https://assets.publishing.service.gov.uk/media/6ae0ba897b7111c482d80a3b/The_Green_Book_2026.pdf), 2026, paragraphs 6.102 and 6.103, page 48
- **Covers:** UK government spending decisions
- **Caveat:** We set the switching value at the break-even point, where benefit equals cost
- **Type:** Standard method. Solving for minutes is our arithmetic:

> break-even minutes per week = cost ÷ (weeks worked x hourly cost x share used) x 60

The same idea gives the longest course that the yearly benefit would pay for:

> break-even course hours = (benefit − license per year) ÷ (hourly cost + learning cost per hour) = $290.03 ÷ $194.05 = about 1.5 hours in the base case

### F7. Change one input at a time

- **Quote:** "examine the effect of changing one factor at a time while holding all others constant"
- **Also:** "Simply varying factors by a subjective plus or minus percentage is not useful and does not constitute a valid sensitivity analysis." That guidance is why every tested setting in this project has its own source
- **Source:** US Government Accountability Office, [Cost Estimating and Assessment Guide, GAO-20-195G](https://www.gao.gov/assets/gao-20-195g.pdf), March 2020, chapter 11, page 134
- **Covers:** US government program costs
- **Caveat:** Changing one input at a time misses what happens when several inputs move together. See F8
- **Type:** Standard method

### F8. Combine settings into a scenario

- **Quote:** "a sensitivity analysis can be conducted to examine the effect of multiple factors changing in relation to a specific scenario"
- **Source:** Same guide as F7, chapter 11, page 137
- **Covers:** US government program costs
- **Working:** the inputs have 6, 1, 1, 2, 4, 2 and 2 settings, so there are 6 x 2 x 4 x 2 x 2 = 192 combinations, or 32 for each time-saved setting
- **Result:** with 0 to 12.4 minutes, 2 of 128 combinations pay back. With about 45 minutes, 17 of 32 do. With about 200 minutes, all 32 do
- **Caveat:** No study has tested these combinations. The counts are not probabilities
- **Type:** Standard method

### F9. Count first-year benefits only

- **Quote:** "Use only the first year of annual benefits in ROI analysis of short-term solutions."
- **Source:** ROI Institute, [Application Guide](https://roiinstitute.net/wp-content/uploads/2026/01/Application-Guide.pdf), 2024, Guiding Principle 9, page 21
- **Covers:** Short workplace programs
- **Caveat:** A cautious counting rule. Training that loses money in year one may still pay back later
- **Type:** Convention

### F10. A low ratio is not a rejection

- **Quote:** "practitioners should not reject a proposal simply because it has a BCR less than a particular value" and "A proposal with a BCR of less than one may still represent value for money." Here, BCR stands for benefit-cost ratio, our back per $1
- **Source:** HM Treasury, UK, [The Green Book](https://assets.publishing.service.gov.uk/media/6ae0ba897b7111c482d80a3b/The_Green_Book_2026.pdf), 2026, paragraphs 6.97 and 6.98, page 47
- **Covers:** Guidance for UK public spending, not for companies
- **Caveat:** The guide also says that proposals with relatively low ratios "should be subject to rigorous scrutiny". So a result below $1 is "not proven", and it needs a closer look
- **Type:** Standard method

### F11. Second source for F1: paid work time is worth what it costs the employer

- **Quote:** "the value of activities conducted during paid work time can be best approximated by the cost of labor to the employer"
- **Source:** US Department of Health and Human Services, [Guidelines for Regulatory Impact Analysis](https://aspe.hhs.gov/sites/default/files/private/pdf/242926/HHS_RIAGuidance.pdf), 2016, chapter 4, page 27
- **Covers:** The effects of US health regulations on people's time
- **Caveat:** Written for regulatory analysis, not training. The guide also adds overhead costs. We use wages and benefits only, so our value per hour is lower than its full approach would give. The same hourly cost also prices the time people spend learning (F3), so a higher value would raise both the benefit and the cost
- **Type:** Standard method

### F12. The same calculation in a published business case

- **Formula in the study:** "B5*B6*12 months*B7*B8", which is users x hours saved per user per month x 12 months x hourly rate x share of time recaptured
- **Working:** the study's first year is 2,010 x 9 x 12 x $38 x 50% = $4,124,520
- **Source:** Forrester Consulting, [The Total Economic Impact of Microsoft 365 Copilot](https://tei.forrester.com/go/microsoft/M365Copilot/docs/TheTEIOfMicrosoft365Copilot.pdf), March 2025, page 28, rows B5 to B9
- **Covers:** A hypothetical company built from customer interviews
- **Caveat:** It shows that the calculation is used in practice. It does not prove that the 50% is right. Microsoft paid for the study
- **Type:** Convention

---

## Model inputs

### I1. Extra time saved: 10 minutes a week (base)

- **Quote:** "Completed training and putting it into practice was associated with an additional 10 minutes saved per week"
- **Source:** UK Home Office, [M365 Copilot evaluation report](https://www.gov.uk/government/publications/m365-copilot-evaluation-report/m365-copilot-evaluation-report), December 15, 2026, section 3.2.2. The [technical report](https://www.gov.uk/government/publications/m365-copilot-evaluation-report/m365-copilot-technical-report), section T.2, reports the estimate as 10.0
- **Covers:** About 9,400 survey responses from around 4,500 UK civil servants who had Microsoft 365 Copilot, an AI assistant for office work
- **What it compares:** staff who put training into practice with staff who had the tool but did not. It is not the total time saved with AI (C1)
- **Caveats:**
  - It shows a link, not proof of cause. Licenses were not assigned at random
  - "Only a quarter of licence holders completed at least one survey"
  - People reported their own time in ranges, such as 30 minutes to 1 hour, and the report used the middle of each range
  - The final survey scored training by how much people agreed with statements such as "the training helped me use M365 Copilot more effectively". That overlaps with the benefit being measured
  - The report does not say how long this training was or what it cost. We price a 7-hour course (I8), so the benefit and the cost come from different training programs
  - The surveys ran for 16 weeks. We assume the saving lasts all year
  - We credit every trained person with 10 minutes. If fewer people put the training into practice, the return is lower
- **Type:** Measured

### I2. Extra time saved: 7.6 to 12.4 minutes a week

- **Working:** 10.0 − 1.96 x 1.24 = 7.6 and 10.0 + 1.96 x 1.24 = 12.4
- **Sources:** The standard error (a measure of statistical uncertainty in the estimate) of 1.24 comes from the Home Office [technical report](https://www.gov.uk/government/publications/m365-copilot-evaluation-report/m365-copilot-technical-report), section T.2, "Time saved" table. The 1.96 multiplier for a 95% range comes from the US National Institute of Standards and Technology [statistics handbook](https://www.itl.nist.gov/div898/handbook/prc/section2/prc222.htm), section 7.2.2.2
- **Covers:** Same people as I1
- **Caveat:** Only random survey variation is captured here. The range does not account for self-reporting errors or the lack of random assignment
- **Type:** Our arithmetic

### I3. Extra time saved: 0 minutes

- **Quote:** The program "raised adoption sharply yet saved teachers no time on any of their core tasks"
- **Source:** World Bank, [Not Faster, but Better: Generative AI and Teacher Skill in Peru](https://documents1.worldbank.org/curated/en/099309210012625906/pdf/IDU-c261aadb-6c32-48af-a07c-9cff5e86c716.pdf), working paper 11476, October 2026, abstract and page 11
- **Covers:** 1,269 sixth-grade teachers in 390 public schools in Lima, Peru
- **Caveat:** This was a randomized trial (where groups are assigned by chance), so it gives stronger evidence of cause than I1. Still, teachers differ from bank staff. The program combined one day of training, a Copilot license, and eight months of light follow-up. Time was self-reported by the 607 teachers who answered the final survey (Table 3). Part of the funding came from the Microsoft AI Economy Institute
- **Type:** Measured

### I4. Weeks worked: 47 a year (base)

- **Quote:** "on average, each user is assumed to work a standard 37 hours a week, with 5 weeks of annual leave per year"
- **Working:** 52 weeks − 5 weeks = 47 weeks. The report states the 5 weeks, not the 47
- **Source:** UK Home Office, [M365 Copilot evaluation report](https://www.gov.uk/government/publications/m365-copilot-evaluation-report/m365-copilot-evaluation-report), December 15, 2026, section 2.5
- **Covers:** UK civil servants
- **Caveat:** An assumption in the report, and a UK one. US staff may have less leave. Public holidays are not mentioned
- **Type:** Our arithmetic

### I5. Full cost of an hour of work: $74.05 (base)

- **Table row:** Finance and insurance industry, total compensation $74.05, consisting of $47.83 in wages and salaries and $26.22 in benefits
- **Source:** US Bureau of Labor Statistics (BLS), [Employer Costs for Employee Compensation, Table 4](https://www.bls.gov/news.release/ecec.t04.htm), September 2026
- **Covers:** Private employers in US finance and insurance
- **Caveat:** A single average spans all roles. Because BLS divides by work hours "plus overtime minus leave hours" ([BLS handbook](https://www.bls.gov/opub/hom/ecec/concepts.htm)), this figure reflects the cost per hour *worked*. We therefore multiply it only by hours worked
- **Type:** Official statistic

### I6. Share of saved time put to work: 50% (base)

- **Quote:** "Each user recaptures 50% of their time to other productive tasks." Row B8 of the table, "Productivity recapture rate", lists the source as "TEI standard", which is Forrester's own convention
- **Source:** Forrester Consulting, [The Total Economic Impact of Microsoft 365 Copilot](https://tei.forrester.com/go/microsoft/M365Copilot/docs/TheTEIOfMicrosoft365Copilot.pdf), March 2025, page 26 for the quote and page 28 for row B8
- **Covers:** A hypothetical company built from customer interviews
- **Caveat:** A modeling convention, not a measurement. Microsoft paid for the study
- **Type:** Convention

### I7. Share of saved time put to work: 72%

- **Quote:** "AI users report putting 72% of their saved time back into work"
- **Source:** London School of Economics and Protiviti, [Beyond the Technology: Who Really Captures AI's Gains at Work](https://www.protiviti.com/sites/default/files/2026-11/lse-generational-surveyreport-bklt-1026-na-en-protiviti.pdf), 2026, section 1.4, page 16
- **Covers:** AI users in a global survey of 3,001 professional employees
- **Caveat:** Participants reported this share themselves. Time redirected to work does not always create value, and Protiviti is a consulting firm
- **Type:** Measured

### I8. Length of the training: 7 hours (base)

- **Quote:** "AI literacy takes an estimated seven hours to reach beginner level and 20 hours to reach advanced level."
- **Source:** World Economic Forum, [Future of Jobs Report 2027](https://www.weforum.org/publications/the-future-of-jobs-report-2027/3-skills-outlook), December 2026, Box 3.2
- **Covers:** Learners on Coursera
- **Caveat:** The estimate was made with Coursera, which sells courses. It does not cover bank staff
- **Type:** Measured

### I9. Length of the training: 3 hours

- **Quote:** "The program lasts about three hours"
- **Source:** American Economic Association trial registry, [trial 19338](https://www.socialscienceregistry.org/trials/19338), August 10, 2026
- **Covers:** Relationship managers at the bank BBVA in Spain and Mexico
- **Caveat:** At the time we read the page, this was a planned course with no posted results
- **Type:** Measured

### I10. Length of the training: 10 hours

- **Quote:** "Each new Microsoft 365 Copilot user undergoes 10 hours of formal training."
- **Source:** Forrester Consulting, [The Total Economic Impact of Microsoft 365 Copilot](https://tei.forrester.com/go/microsoft/M365Copilot/docs/TheTEIOfMicrosoft365Copilot.pdf), March 2025, page 44
- **Covers:** The same hypothetical company as I6
- **Caveat:** A modeling assumption based on interviews. Microsoft paid for the study
- **Type:** Convention

### I11. Length of the training: 20 hours

- **Quote, source, coverage and caveat:** Same as I8, for advanced AI literacy
- **Type:** Measured

### I12. Cost of providing an hour of learning: $120 (base)

- **Quote:** "The average cost per learning hour used in 2025 across organizations was $120"
- **Source:** Association for Talent Development (ATD), [2026 State of the Industry](https://assets.td.org/asset/5642a385-a10f-4d30-9c75-d0165cb6ad5f/192605-SOIR-2026-Report.pdf), 2026, page 16
- **Covers:** 340 organizations across many industries, 2025 data
- **Caveat:** Rather than pricing an AI course specifically, this figure averages all types of workplace training. We found no reliable price for an AI course
- **Type:** Measured

### I13. Cost of providing an hour of learning: $50.66

- **Working:** $846 spent per employee ÷ 16.7 learning hours per employee = $50.66
- **Source:** Same ATD report as I12. The $846 figure appears on page 13, and the 16.7 hours appear on page 9
- **Covers:** Same organizations as I12
- **Caveat:** ATD does not explain why this implied cost differs from its reported $120, so we test both
- **Type:** Our arithmetic

### I14. AI tool license: $0 (base)

- **Reason:** Everyone behind the 10-minute result (I1) already had a license, so the result measures training on top of the tool. The report surveyed people "based on when staff received their licence"
- **Source:** UK Home Office, [M365 Copilot evaluation report](https://www.gov.uk/government/publications/m365-copilot-evaluation-report/m365-copilot-evaluation-report), December 15, 2026, section 2.2
- **Covers:** Same people as I1
- **Caveat:** If the bank must buy the tool, use I15. The tool may also save time without training, and we do not count that
- **Type:** Convention

### I15. AI tool license: $360 a year

- **Quote:** "$30.00 user/month, paid yearly"
- **Working:** $30 x 12 months = $360
- **Source:** Microsoft, [Microsoft 365 Copilot pricing for enterprise](https://www.microsoft.com/en-us/copilot/pricing/enterprise), read December 27, 2026
- **Covers:** Business customers
- **Caveat:** Microsoft 365 apps are excluded, some features cost extra, and published prices "may not reflect the actual list price"
- **Type:** Our arithmetic

### I16. Extra time saved: about 200 minutes a week

- **Quote:** "Employees who received AI training report saving 22% of their working hours, compared with 13% among those who received no training"
- **Working:** 22% − 13% = 9 points. 9% x 37 hours x 60 = 199.8 minutes. The 37-hour week comes from the Home Office report (I4), because this survey reports shares, not minutes
- **Source:** London School of Economics and Protiviti, [Beyond the Technology: Who Really Captures AI's Gains at Work](https://www.protiviti.com/sites/default/files/2026-11/lse-generational-surveyreport-bklt-1026-na-en-protiviti.pdf), 2026, section 2.2, page 20, Figure 16
- **Covers:** A global survey of 3,001 professional employees
- **Caveats:**
  - It is a raw difference. It does not adjust for who gets trained, and trained people may differ in other ways
  - Time is self-reported, at one point in time
  - The same report also gives a much smaller adjusted figure (I17)
  - A follow-up survey by the same team, after last year's edition of this report, found little difference (C5)
- **Type:** Our arithmetic

### I17. Extra time saved: about 45 minutes a week

- **Quote:** "Providing AI tools shows no association with time saved once other factors are accounted for, while training offers only a modest level of time savings."
- **Working:** the report prints no number, so we measured the point on its chart: about 2.03 percentage points. 2.03% x 37 hours x 60 = 45 minutes, rounded. The 37-hour week comes from the Home Office report (I4). The bar around the point runs from about 0.4 to 3.7 points, or about 9 to 81 minutes
- **Source:** same report as I16, page 32, Figure 34, and page 6 for the quote. The report describes the link as statistically significant
- **Covers:** Same survey as I16
- **Caveats:**
  - Read from a chart, so it is approximate
  - The adjustment includes confidence with AI and having AI in a standard workflow. Training may work through those, so this figure may be too low
  - It is one self-reported survey at one point in time, so it is not proof of cause
  - The report agrees: "we cannot conclude that these relationships are causal" (page 7)
- **Type:** Our arithmetic

---

## Data

### D1. Workers and pay in finance and insurance

- **Value:** 6,281,650 workers across the industry (code 52), spanning 22 job groups that sum to the total exactly
- **Source:** BLS, [Occupational Employment and Wage Statistics, national industry-specific file](https://www.bls.gov/oes/special-requests/oesm25in4.zip), May 2025, listed on the [tables page](https://www.bls.gov/oes/tables.htm)
- **Covers:** Wage and salary workers in US finance and insurance
- **Caveat:** BLS omits some small counts. Of 276 roles, 258 have a published worker count, covering 6,272,100 workers, or 99.8% of the industry
- **Type:** Official statistic

### D2. Expected job growth and AI exposure by role

- **Value:** Expected change in US jobs from 2025 to 2035, along with one of four AI exposure categories for each role
- **Source:** BLS, [exposure categories and employment projections file](https://www.bls.gov/emp/ind-occ-matrix/ai-exposure-categories.xlsx), 2026
- **Covers:** The whole US economy, rather than finance alone
- **Caveat:** These figures are projections rather than certainties
- **Type:** Official statistic

### D3. What the AI exposure categories mean

- **Quote:** "Exposure does not imply job loss, productivity gains, automation probability, or wage effects." Also: "The exposure category is relative to other occupations."
- **Source:** BLS, [exposure categories page](https://www.bls.gov/emp/publications/ai-exposure-categories.htm), last changed November 30, 2026
- **Covers:** The four categories (Low, Moderate, High, and Very high), which combine five outside studies
- **Caveat:** The source page currently writes "Super Intelligence (SI)" to mean artificial intelligence; we write AI. The categories do not identify who needs training
- **Type:** Official statistic

### D4. Job growth wording

- **Published definitions for 2025 to 2035:**

| BLS wording | Projected change |
| --- | --- |
| Much faster than average | increase 7 percent or more |
| Faster than average | increase 5 percent to 6 percent |
| As fast as average | increase 3 percent to 4 percent |
| Slower than average | increase 1 percent to 2 percent |
| Little or no change | increase less than 1 percent to decrease less than 1 percent |
| Decline | decrease 1 percent or more |

- **Source:** BLS, [Occupational Outlook Handbook, frequently asked questions](https://www.bls.gov/ooh/about/ooh-faqs.htm), August 27, 2026, "What are the definitions of the key phrases used to describe projected changes in employment?"
- **Covers:** All handbook roles
- **Caveat:** Although the FAQ page does not mention it, BLS rounds to the nearest whole percent before choosing a label. Role pages show this in practice: photographers stand at −0.7% in the data file and "−1% (Decline)" in the [handbook](https://www.bls.gov/ooh/media-and-communication/photographers.htm), while sales managers stand at 4.5% and "4% (As fast as average)" in the [handbook](https://www.bls.gov/ooh/management/sales-managers.htm). We round the same way
- **Type:** Official statistic

---

## Context

### C1. Time saved by the tool overall: 1 hour 42 minutes a week

- **Quote:** "In the final survey, users reported an average saving of 1 hour 42 minutes per week"
- **Source:** UK Home Office, [M365 Copilot evaluation report](https://www.gov.uk/government/publications/m365-copilot-evaluation-report/m365-copilot-evaluation-report), December 15, 2026, executive summary
- **Covers:** Licensed Copilot users in the final survey
- **Caveat:** Self-reported. This is the total for the tool. I1 is the extra part linked to training
- **Type:** Measured

### C2. The Home Office recommends more training

- **Quote:** "expand and continue with structured training and support, ensuring colleagues across grades and business areas can build confidence and competence"
- **Source:** same report as C1, section 4.1
- **Why we differ:** the Home Office looked at confidence, use and other goals, and scaled money benefits over a three-year contract for the tool. We ask only whether training pays back in the first year
- **Type:** Measured

### C3. A gain that is not time: better use of AI

- **Quote:** treated teachers "wrote better prompts and were better at judging when an AI output was inadequate"
- **Source:** World Bank, [Not Faster, but Better: Generative AI and Teacher Skill in Peru](https://documents1.worldbank.org/curated/en/099309210012625906/pdf/IDU-c261aadb-6c32-48af-a07c-9cff5e86c716.pdf), October 2026, page 11
- **Covers:** Same trial as I3
- **Caveat:** Teachers, not bank staff. We put no money value on it
- **Type:** Measured

### C4. A gain that is not time: confidence

- **Quote:** "completing training and putting it into practice was associated with a +0.21 increase in confidence"
- **Source:** same report as C1, section 3.3.5
- **Covers:** Same people as I1, on a scale from 0 to 5
- **Caveat:** An association, self-reported. We put no money value on it
- **Type:** Measured

### C5. A follow-up survey found little difference in time saved

- **Quote:** moving from no interest in training to company-provided training "barely shifted the amount of time saved"
- **Source:** California Management Review, [Why AI Training Is Driving Adoption but Not Sustainable Productivity](https://cmr.berkeley.edu/2026/10/why-ai-training-is-driving-adoption-but-not-sustainable-productivity/), October 2, 2026
- **Covers:** 859 workers, surveyed as a follow-up to last year's edition of the report in I16. It was written by the authors of that report and one more author
- **Caveat:** It compares groups by the training they had or wanted. It gives no exact difference in minutes, and most people in every group reported saving 0 to 3 hours a week
- **Type:** Measured

---

## The problem

### P1. Job ads for the most exposed roles mention training least

- **Value:** In mid-2026, training appeared in 3.9% of US job ads for roles most exposed to AI, 7.5% for medium exposure, and 10.1% for the least exposed
- **Source:** Indeed Hiring Lab and World Economic Forum, [Employers Are Offering More Training, but Not for Those Who May Need It Most](https://hiringlab.indeed.com/2026/12/02/world-economic-forum-future-of-jobs/), December 2, 2026, chart by AI exposure. The same chart is Figure B3.4 in the [Future of Jobs Report 2027](https://www.weforum.org/publications/the-future-of-jobs-report-2027/3-skills-outlook), Box 3.5
- **Covers:** US job ads on Indeed that mention on-the-job or paid training
- **Caveat:** Ads here cover training of any kind rather than AI training specifically, and retail and sales jobs are excluded. Postings reflect what employers advertise rather than what they deliver, and AI exposure uses Indeed's own measure rather than the BLS one
- **Type:** Measured

### P2. Training budgets fell

- **Quote:** "This is a $408 decrease from 2024, when the average spend per employee was $1,254." The 2025 average was $846
- **Source:** ATD, [2026 State of the Industry](https://assets.td.org/asset/5642a385-a10f-4d30-9c75-d0165cb6ad5f/192605-SOIR-2026-Report.pdf), 2026, page 13
- **Covers:** 340 organizations for 2025 and 539 for 2024
- **Caveat:** The two years cover different sets of organizations. ATD notes that less travel and more automated administration may account for part of the drop
- **Type:** Measured

---

## The pilot

### T1. Compare a trained group with an untrained group, chosen at random

- **Quote:** "The most accurate and credible approach to isolating the effects of talent development programs is control group arrangement" and "if feasible, the selection of participants for each group should be on a random basis"
- **Source:** ROI Institute and ATD Press, [ROI Basics, second edition](https://roiinstitute.net/wp-content/uploads/2021/06/ROI-Basics-Second-Edition_ebook.pdf), 2019, chapter 4, page 88. The UK government's [Magenta Book](https://assets.publishing.service.gov.uk/media/6a1ee976b95db968c8f3bd9b/CCS0126982978-001_PN10541411_Magenta_Book_Update_V2_Accessible__1_.pdf), May 2026, page 79, explains the reason: differences can then "be considered to be the result of the intervention alone"
- **Covers:** Training programs and policy evaluation in general
- **Caveat:** Groups should stay separate so that the untrained group does not learn from the trained group
- **Type:** Standard method

### T2. Check use of the skill within three months

- **Quote:** data on use of the skill is collected "no longer than three months after the program"
- **Source:** ROI Institute and ATD Press, [ROI Basics, second edition](https://roiinstitute.net/wp-content/uploads/2021/06/ROI-Basics-Second-Edition_ebook.pdf), 2019, page 81. ATD's [Levels of Evaluation](https://assets.td.org/m/2b8077ed89db532c/original/Levels-of-Evaluation-0.pdf), page 2, agrees: "A few weeks to three months after the program"
- **Covers:** Workplace training programs
- **Caveat:** A guideline. Skills used right away can be checked sooner
- **Type:** Convention

### T3. Measure business results from three months on

- **Quote:** impact data "will be collected beyond the three-month mark"
- **Source:** same book and page as T2. ATD's [Levels of Evaluation](https://assets.td.org/m/2b8077ed89db532c/original/Levels-of-Evaluation-0.pdf), page 3, gives "Three months to one year after the program"
- **Covers:** Workplace training programs
- **Caveat:** The book says this happens in some programs, so the timing is a choice
- **Type:** Convention

### T4. Set the pilot size with a power calculation

- **Quote:** "evaluators should conduct power calculations, which are analyses that determine the chance that an evaluation can detect the effect of a policy"
- **Source:** HM Treasury, UK, [Magenta Book](https://assets.publishing.service.gov.uk/media/6a1ee976b95db968c8f3bd9b/CCS0126982978-001_PN10541411_Magenta_Book_Update_V2_Accessible__1_.pdf), May 2026, section 3.5.1, page 83
- **Covers:** Policy evaluation in general
- **Caveat:** Calculating a pilot size requires the bank's own data on how much time savings vary across staff. Without that data, we do not specify a pilot size
- **Type:** Standard method

### T5. Power calculation formula

> people per group = 2 x (1.96 + 0.84)² x (standard deviation ÷ difference to detect)²

- **Quote:** "When we compare two independent group means, we can use the following simple formula to determine an adequate sample size." Here, 1.96 sets a two-sided 5% significance level (a 5% risk of seeing a difference when none exists), and 0.84 sets 80% power (an 80% chance of detecting an effect of the chosen size)
- **Source:** Restorative Dentistry & Endodontics, [Statistical notes for clinical researchers: Sample size calculation 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4751211/), February 2016, "Calculation of sample size" and Table 2
- **Covers:** Comparing the averages of two equal, independent groups
- **Caveat:** Although written for clinical research, the formula applies generally. Pilots that train entire branches require more participants
- **Type:** Standard method

In plain words: a standard deviation measures how much people normally differ from one another. The smaller the effect you want to detect, the more participants you need.

### T6. A bank has registered this kind of trial

- **Value:** A trial at BBVA plans "approximately 150 branches and 350 relationship managers" in each group, designed to detect an effect of "approximately 0.23 standard deviations"
- **Source:** American Economic Association trial registry, [trial 19338](https://www.socialscienceregistry.org/trials/19338), August 10, 2026
- **What it will measure:** AI use, the time taken by selected internal processes, "Customer satisfaction and client-experience indicators" and, as a secondary outcome, "Quality and personalization of client interactions"
- **Covers:** More than 700 relationship managers across about 300 branches in Spain and Mexico
- **Caveat:** The 0.23 figure is the smallest effect the trial is planned to detect, not an observed result. The registry listed the trial as "In development" when we read it. It assumes a two-sided 5% significance level and 80% power
- **Type:** Measured

### T7. Our check of the BBVA plan: 297 people per group

- **Working:** 2 x (1.96 + 0.84)² ÷ 0.23² = 15.68 ÷ 0.0529 = 296.4, rounded up to 297
- **Sources:** Formula from T5 and target effect size from T6
- **Caveat:** Grouping participants by branch raises the required sample size, which this individual-level check does not yet reflect. That is consistent with BBVA's plan of about 350 people per group
- **Type:** Our arithmetic

### T8. Scale example: about $475,000 to train one group

- **Working:** 350 people (T6) x $1,358.35 per person (base case) = $475,422.50
- **Caveat:** An example, not a budget. It covers the trained group only, at our 7-hour course cost. BBVA's own course lasts about three hours
- **Type:** Our arithmetic

---

## What we looked for and did not find

- **Which roles gain most from AI training.** No source establishes this, so we do not rank roles or recommend who should be trained first.
- **The effect of AI training on time saved by bank staff.** The BBVA trial (T6) may answer this. We found no published results.
- **The price of a single AI course.** Instead, we use the average hourly cost across all workplace training.
- **The length and cost of the training behind the time-saved figures.** The Home Office does not give them, so we price a typical beginner course.
- **The money value of gains other than time, such as better prompts or more confidence (C3, C4).** We leave out these benefits rather than assuming they have zero value.

## What we removed and why

The project owner asked for a source for every formula. That check found errors in an earlier version, which is not in this repository. The earlier version ranked roles and recommended a training plan, but its key steps had no source.

| Removed | Why |
| --- | --- |
| "Training closes 20% of the AI gap" | We made this number up. No study reports it or anything like it |
| The AI gap (what AI could do minus what it does today) | Because the two scores are built differently, subtracting one from the other has no clear meaning. No source links a wider gap to larger gains from training |
| The average of human and AI ratings | No published source combines them by taking an average |
| Treating a share of tasks as a share of work hours | The ratings count individual tasks without measuring how long each task takes |
| Paid leave counted twice | We multiplied annual pay, which already includes paid leave, by a cost ratio that also includes it. The revised model uses hours worked and cost per hour worked |
| $846 as the price of one course | This figure is the average annual spend per employee across all training |
| 16.7 hours as the length of one course | This figure is the yearly average across all training |
| Ranking of roles, funded roles and the three-plan comparison | These outputs depended on the AI gap |
| The four training types (Upskill, Reskill, Maintain, Plan ahead) | Both the category names and the cut-offs were our own choices |
| Leaving out small groups and chief executives | Those exclusion rules were our own choices |
| A pilot of one in four people | No source supports a fixed share. Pilot size requires a power calculation (T4) |
| The pass mark of 8 more tasks per 100 | This threshold relied on the AI gap |
| Test ranges such as "plus or minus 10 points" | US government guidance states that ranges without a valid basis are "not useful" (F7) |
| Survey data on time saved with AI by job group (St. Louis Fed) | It measures how much people use AI, not what training changes. Its terms of use may also limit publishing |
| The $2 million budget and 10,000 employees | Both were example placeholders. Because the updated result is calculated per person, neither figure is needed |

The answer changed as well. The earlier version showed a small gain from training chosen roles. This version says the evidence is split and recommends a test.

## Links that need care

Every source above was opened, and every quoted passage was verified directly on the page or in the file.

- **BLS, World Economic Forum and GAO pages** block some automated tools. If a link fails, open it in a browser.
- **Consulting and vendor sources** (Forrester, Protiviti, Microsoft) have a commercial interest. The entries name who made or paid for each one.
