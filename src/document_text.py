"""Every sentence in the memo and slides.

Words in {braces} are filled in by 6_build_documents.py, from outputs/results.json.
Edit the wording freely, but keep the {braces} and never type a result by hand.
docs/evidence.md gives the source and the limits of every fact.
"""

# Short names for the settings in the tables. The codes match docs/evidence.md.
SOURCE_NAMES = {
    "I1": "UK Home Office survey",
    "I2": "Home Office 95% range",
    "I3": "World Bank trial in Peru",
    "I4": "UK Home Office",
    "I5": "US Bureau of Labor Statistics",
    "I6": "Forrester, paid for by Microsoft",
    "I7": "LSE and Protiviti survey",
    "I8": "World Economic Forum with Coursera",
    "I9": "planned course at the bank BBVA",
    "I10": "Forrester, paid for by Microsoft",
    "I11": "same source as 7 hours",
    "I12": "Association for Talent Development",
    "I13": "same source, yearly averages",
    "I14": "staff already have the tool",
    "I15": "Microsoft price",
    "I16": "LSE/Protiviti, raw",
    "I17": "LSE/Protiviti, adjusted",
}

INPUT_NAMES = {
    "minutes_saved_per_week": "Extra time per week",
    "weeks_worked": "Weeks worked in a year",
    "hourly_cost": "Cost of an hour of work",
    "share_used": "Saved time put to work",
    "course_hours": "Course length",
    "learning_cost_per_hour": "Cost to provide an hour of learning",
    "license_per_year": "AI tool license per year",
}

# Exhibit numbers follow the reading order of the slides. The memo has its own numbers.
EXHIBITS = {
    "method": "Exhibit 1",
    "result": "Exhibit 2",
    "combinations": "Exhibit 3",
    "limits": "Exhibit 4",
    "backup_changes": "Backup, Exhibit 5",
}

MEMO = {
    "title": "Does AI training pay off for the bank?",
    "to": "Chief HR Officer",
    "from": "[Your name]",
    "date": "December 2026",
    "subject": "Test AI training before paying for everyone",
    "note": "The bank is fictional. AI training means teaching staff to use AI tools. AI tools researched the topic, wrote the "
            "code and drafted this memo. The project owner chose the topic and required a source for every number.",

    "problem": "Teaching one employee to use AI costs a bank about {cost}. We found no clear proof that the bank earns this back "
               "in the first year. One study found no time saved. Another found a large gain. So should the bank train everyone "
               "now, or test first?",

    "recommendation_heading": "Recommendation",
    "recommendation": [
        "Run a pilot before training everyone. Assign staff by chance to early or later training.",
        "The answer depends mostly on how much extra time training saves, and published studies disagree.",
    ],

    "reasons_heading": "Reasons",
    "main_reason": "To compare time with cost, we turn it into dollars. In our base case, {seen} extra minutes a week is {hours_a_year} hours a "
                   "year. We count {share} of that, {hours_used} hours, as put to work. At {hourly} an hour, that is worth {value}. "
                   "The chart does the same for all four published estimates, which come from three studies.",
    "chart_number": "Exhibit 1",
    "chart_title": "One of four estimates covers the cost",
    "table_title": "Only the time saved can lift the return above $1 on its own",
    "chart_note": "Sources: World Bank, 2026. UK Home Office, 2026. London School of Economics (LSE) and Protiviti, 2026; dollar "
                  "values are our calculation, and the adjusted figure and its range are read from a chart because the report prints no number. "
                  "Method: ROI Institute; US Department of Health and Human Services. {share}: Forrester convention, paid for by "
                  "Microsoft.",
    "reasons": [
        "In our base case, {value} comes back on a cost of {cost}, or about {back} per $1. At about {raw_value}, the raw survey "
        "difference, about {raw_back} comes back per $1.",
        "The adjusted survey estimate has a wide range, about {adjusted_low} to {adjusted_high}, which crosses the cost.",
        "Training is scarce, yet that does not prove it pays. Only {mentions_high} of US job ads for the jobs most "
        "exposed to AI mention any training, versus {mentions_low} for the least exposed (Indeed and World Economic "
        "Forum, 2026).",
    ],

    "cost_heading": "Cost and return",
    "cost": "Training one person costs about {cost}, including paid learning time. Our base case uses the UK figure, the only "
            "printed number we found that adjusts for earlier AI use. The table changes one input at a time.",
    "table_header": ["Input", "Base case and source", "Other published values, and back per $1"],
    "table_none": "None found",
    "table_note": "Full sources and limits: docs/evidence.md. The license is $0 because everyone in the UK survey already had "
                  "the tool.",
    "combinations": "We also tested every input combination. At {low} to {high} minutes saved, {low_paying} of "
                    "{low_tested} pay back; at about {adjusted}, {adjusted_paying} of {group_tested}; at about {raw}, "
                    "all {group_tested}. These are counts, not probabilities.",

    "limits_heading": "Limits",
    "limits": [
        "The surveys show links, not proof. All time is self-reported, and no study covers only bank staff.",
        "The adjusted survey figure may be too low. It also adjusts for confidence and workflow, which training may improve.",
        "The {seen} minutes compare staff who put training into practice with others who had the tool but did not. We "
        "count that gain for every trainee all year; the UK surveys ran 16 weeks.",
        "The UK report gives no length or cost for its training, so we price a {hours}-hour course. At {seen} minutes, only a "
        "course of about {break_even_hours} hours would break even.",
        "Some gains are not priced here. In Peru, trained teachers wrote better prompts and were better at spotting "
        "weak AI answers.",
        "The UK Home Office recommends more structured training. It looked at confidence, use and other goals. We ask only "
        "whether training pays back in the first year.",
        "UK guidance for public spending says not to reject a proposal only because its return is less than a particular value. "
        "It also asks for rigorous scrutiny when the return is low (Green Book, 2026).",
        "We found no source that shows which roles gain most, so we do not say who to train first.",
    ],

    "next_heading": "Next steps",
    "next": [
        "Choose by chance who is trained now and who is trained later. This starts the training and tests it.",
        "Set the size with a power calculation, which shows how many people are needed to detect a real difference. It needs "
        "the bank's own data. For scale only, the bank BBVA has registered a trial with about {bbva_people} people per group. "
        "Training one such group would cost about {pilot_cost} in our base case.",
        "Check within {use_months} months whether people use what they learned. From {results_months} months on, compare time and "
        "quality. BBVA plans to track customer satisfaction, for example.",
        "Train more people if the measured benefits cover the cost.",
    ],
    "next_note": "Sources: ROI Institute and ATD Press, 2019. UK Treasury, Magenta Book, 2026. American Economic Association "
                 "trial registry, trial 19338.",
}

# Each slide shows a picture and about 30 words at most. The notes carry the explanation.
SLIDES = {
    "title": {
        "title": "The evidence is split on whether AI training pays off, so test it first",
        "question": "Does AI training pay off for a bank?",
        "figures": [("{cost}", "cost per trained person"),
                    ("{no_value} to {raw_value}", "estimated first-year value"),
                    ("1 of 4", "estimates covers the cost")],
        "byline": "[Your name]  |  December 2026  |  For the Chief HR Officer of a fictional bank",
        "source": "AI tools researched the topic, wrote the code and drafted the slides. The project owner chose the topic and "
                  "required a source for every number.",
        "notes": (
            "Hello, my project asks a simple question: does AI training pay off for a bank? By AI training, I mean "
            "teaching staff to use AI tools.\n\n"
            "In short, it is not proven because the evidence is split. Training one person costs about {cost}. Published "
            "studies give four estimates of the time saved. In dollars, they run from {no_value} to about {raw_value} in the "
            "first year. Only one of the four covers the cost. I will show how we got these numbers.\n\n"
            "Published studies cannot settle this, so I recommend a pilot. Chance decides who is trained first and "
            "who is trained later. That starts the training and tests it at once.\n\n"
            "The bank is fictional, but every input comes from a published source. AI tools helped research, code and "
            "draft this project."
        ),
    },
    "problem": {
        "title": "Training costs {cost} a person, with no clear proof it pays back",
        "cost": ("{cost}", "to teach one employee to use AI"),
        "findings": [("No time saved", "World Bank trial, teachers in Peru"),
                     ("A large gain", "LSE and Protiviti, international survey")],
        "points": ["Train everyone now, or test first?"],
        "source": "Sources: project calculation from published inputs (backup slide {backup_inputs}). World Bank, 2026. LSE and "
                  "Protiviti, 2026 (raw difference).",
        "notes": (
            "Let's start with the problem. Teaching one employee to use AI costs a bank about {cost}. That includes the "
            "time people are paid while they learn.\n\n"
            "We found no clear proof that the bank earns this back in the first year. The studies point in different "
            "directions.\n\n"
            "One study found no time saved. It was a randomized trial with teachers in Peru. Another found a large gain, "
            "about {raw} minutes a week. That is a raw difference between trained and untrained people. After adjusting for "
            "other factors, it is about {adjusted} minutes.\n\n"
            "So should the bank train everyone now, or test first? To answer that, we need time and cost in the same unit. The "
            "next slide shows how we turn minutes into dollars."
        ),
    },
    "method": {
        "title": "How {seen} minutes a week becomes {value}",
        "value_name": "Value",
        "value_blocks": [("{seen} minutes", "extra time a week"), ("{hours_a_year} hours", "over {weeks} weeks"),
                         ("{hours_used} hours", "put to work ({share})"), ("{hourly}", "cost of an hour")],
        "value_result": "{value}",
        "cost_name": "Cost",
        "cost_blocks": [("{hours} hours", "course length"), ("{hourly}", "cost of an hour"),
                        ("{learning}", "providing an hour of learning")],
        "cost_result": "{cost}",
        "points": ["{value} ÷ {cost} = about {back} back for each $1 in the first year"],
        "source": "Method: ROI Institute; US Department of Health and Human Services. {share}: Forrester convention, paid for by "
                  "Microsoft. First-year benefits only. The AI tool license is $0 in the base case. All inputs: backup slide "
                  "{backup_inputs}.",
        "notes": (
            "Here is how we turn time into money, for one trained person in the first year. We start with one study, our base "
            "case. A UK Home Office survey found about {seen} extra minutes a week. It is the only printed number we found that "
            "adjusts for earlier AI use.\n\n"
            "{seen} minutes a week adds up to {hours_a_year} hours over {weeks} weeks, and we count {share} of that, {hours_used} "
            "hours, as put to work. Each of those hours is worth {hourly}, the cost of an hour of work, so the value is "
            "{value}.\n\n"
            "The bottom row shows the cost. Staff are paid while learning, so we count their time and add the cost of providing "
            "the learning. That gives {cost}. So about {back} comes back per dollar.\n\n"
            "The method is standard, but the {share} is a convention, so we also tested {share_high}. Next, we do the same for "
            "every published estimate."
        ),
    },
    "result": {
        "title": "One of four estimates covers the cost",
        "points": ["The range of the adjusted survey estimate crosses the cost line."],
        "source": "Sources: World Bank, 2026. UK Home Office, 2026. LSE and Protiviti, 2026 (adjusted figure and range read from a "
                  "chart). Dollar values are our calculation. We price a {hours}-hour course. The UK report gives no length or cost for its "
                  "training.",
        "chart_description": "Dot plot of the first-year value of time saved per trained person, against a cost of {cost}. Teachers "
                             "in Peru: {no_value}. UK civil servants: {value}. International survey: about {adjusted_value} adjusted "
                             "and about {raw_value} raw. The adjusted range, about {adjusted_low} to {adjusted_high}, crosses the cost.",
        "notes": (
            "Now we use the same calculation for all four estimates. The dashed line is the cost from the last slide, {cost}. "
            "Only one estimate is above it.\n\n"
            "A randomized trial with teachers in Peru found no time saved, so the value is {no_value}. The UK survey is our "
            "{value} from before. It compares people who put training into practice with peers who had the tool but did "
            "not.\n\n"
            "An international survey shows a raw difference worth about {raw_value}. Adjusted for other factors, it is about "
            "{adjusted_value}, just below the cost. We read that from a chart, and its range is wide, about {adjusted_low} to "
            "{adjusted_high}. That range crosses the cost line, so this survey cannot settle the question.\n\n"
            "One limit: the UK report gives no length or cost for its training, so we price a {hours}-hour course."
        ),
    },
    "combinations": {
        "title": "Time saved decides which combinations pay back",
        "points": ["Each square is one combination of published inputs. Filled squares pay back in the first year."],
        "source": "Source: project calculation from published inputs, listed in docs/evidence.md. These are counts, not "
                  "probabilities.",
        "chart_description": "Grid of squares, one per input combination, grouped by minutes saved. At {low} to "
                             "{high} minutes, {low_paying} of {low_tested} pay back; at about {adjusted}, "
                             "{adjusted_paying} of {group_tested}; at about {raw}, all {group_tested}.",
        "notes": (
            "The estimates disagree, so what decides the answer? We tested every combination of published inputs. Each square is one "
            "combination, and a filled square pays back in the first year.\n\n"
            "Look from left to right. At {low} to {high} extra minutes a week, only {low_paying} of {low_tested} "
            "squares are filled. About {adjusted} minutes fills {adjusted_paying} of {group_tested}. At about {raw} "
            "minutes, every square is filled.\n\n"
            "Course length, course cost and the tool license matter less than time saved. Do not read these squares "
            "as chances of success. They only count the cases we tested, and no study tested these exact mixes.\n\n"
            "The bank's first question should be this: how much time does training really save our own people?"
        ),
    },
    "limits": {
        "title": "Only one study used random groups",
        "columns": ["World Bank trial", "UK Home Office survey", "LSE and Protiviti survey"],
        "rows": [
            ("Groups chosen by chance", [("yes", "Yes"), ("no", "No"), ("no", "No")]),
            ("Adjusts for differences", [("yes", "By random choice"), ("partly", "Earlier AI use"), ("partly", "Only the {adjusted}")]),
            ("Time measured directly", [("no", "Self-reported"), ("no", "Self-reported"), ("no", "Self-reported")]),
            ("Bank staff", [("no", "Teachers"), ("no", "Civil servants"), ("no", "Many jobs")]),
        ],
        "source": "Sources: World Bank, working paper 11476, 2026. UK Home Office, M365 Copilot evaluation, 2026. LSE and Protiviti, "
                  "2026. Limits of each study: docs/evidence.md.",
        "notes": (
            "Every study has limits. Only the Peru trial chose groups by chance, making it stronger, yet teachers are "
            "not bank staff. Both surveys show links, not proof. Across all three, people reported their own time.\n\n"
            "The adjusted figure of about {adjusted} minutes may be too low because it also adjusts for confidence. "
            "We assume the saving lasts all year, though the UK surveys ran 16 weeks.\n\n"
            "Some gains are not priced here. In Peru, trained teachers wrote better prompts and were better at "
            "spotting weak AI answers. The UK Home Office recommends more structured training. It looked beyond "
            "first-year returns.\n\n"
            "UK public spending guidance says not to reject a proposal only because its return is less than a "
            "particular value. It also asks for rigorous scrutiny. I think a pilot delivers both."
        ),
    },
    "pilot": {
        "title": "Recommendation: run a randomized pilot",
        "groups": [("Group 1", "Trained first"), ("Group 2", "Not trained yet"), ("", "Trained later")],
        "milestones": [
            ("Start", "Choose groups by chance"),
            ("Within {use_months} months", "Check who uses the skill"),
            ("From {results_months} months on", "Compare time and quality"),
            ("Decide", "Train more if benefits cover the cost"),
        ],
        "points": ["Set the pilot size with a power calculation, using the bank's own data."],
        "source": "Sources: ROI Institute and ATD Press, 2019. HM Treasury, Magenta Book, 2026.",
        "chart_description": "Timeline with two groups chosen by chance. Group 1 is trained first. Group 2 is trained later.",
        "notes": (
            "What should the bank do? I recommend a pilot.\n\n"
            "Choose by chance who is trained now and who is trained later. That starts training while giving a fair "
            "comparison.\n\n"
            "Set the size with a power calculation, which shows how many people we need to detect a real difference. "
            "That requires the bank's own data, so this project gives no number. For scale only, BBVA has registered "
            "a trial with about {bbva_people} people per group. In our base case, training one group of that size "
            "would cost about {pilot_cost}.\n\n"
            "Within {use_months} months, check whether staff use the skill. From {results_months} months on, compare "
            "time and quality. BBVA plans to track customer satisfaction, for example.\n\n"
            "If benefits cover the cost, train more people. Thank you. I'm happy to take questions."
        ),
    },
    "backup_inputs": {
        "title": "Backup. Every base-case input has a listed source",
        "table_header": ["Input, per person", "Base case", "Source"],
        "source": "Links, page numbers and limits: docs/evidence.md.",
        "notes": (
            "This backup slide lists the seven inputs in the base case and their sources.\n\n"
            "Some sources are weaker than others. The {share} of saved time put to work is a convention from Forrester, in a study "
            "paid for by Microsoft. The {hours} hours come from an estimate made with Coursera, which sells courses.\n\n"
            "The license is $0 because everyone in the UK survey already had the tool."
        ),
    },
    "backup_changes": {
        "title": "Time saved matters most",
        "source": "Source: project calculation from published inputs, listed in docs/evidence.md.",
        "chart_description": "Bars from the worst to best published value of each input, showing money back per $1. "
                             "The base case is {back}. About {adjusted} minutes saved is close to $1, and about {raw} "
                             "minutes gives about {raw_back}. No other input reaches $1. The best is a "
                             "{short_hours}-hour course, at {short_back}.",
        "notes": (
            "This backup slide changes one input at a time. Each bar runs from the worst to best published value. The "
            "widest bar matters most. The dashed line marks one dollar, where training pays for itself.\n\n"
            "Time saved has the widest bar by far. At about {raw} extra minutes a week, about {raw_back} comes back "
            "per dollar, pushing the bar off the scale. At about {adjusted} minutes, the bank gets close to one "
            "dollar. No other input reaches that mark. The best is a {short_hours}-hour course, at about "
            "{short_back}."
        ),
    },
    "backup_job_ads": {
        "title": "Backup. Job ads mention training least for the jobs most exposed to AI",
        "figures": [("{spend_before}", "average training spend per employee, 2024"), ("{spend_after}", "average, 2025")],
        "source": "Sources: Indeed Hiring Lab and World Economic Forum, December 2026 (any training, without retail and sales jobs). "
                  "Association for Talent Development, 2026 (the two years cover different organizations).",
        "chart_description": "Bar chart. Share of US job ads that mention training: most exposed to AI {mentions_high}, medium "
                             "{mentions_medium}, least exposed {mentions_low}.",
        "notes": (
            "This backup slide shows how often US job ads mention training. For jobs most exposed to AI, the share is "
            "{mentions_high}. For the least exposed, it is {mentions_low}.\n\n"
            "These ads mention training of any kind, not only AI training. Retail and sales jobs are left out. An ad shows "
            "what an employer advertises, not what it delivers.\n\n"
            "Average training spend per employee was {spend_before} in 2024 and {spend_after} in 2025. Each year covers "
            "different organizations, so the comparison is not perfect.\n\n"
            "Training is scarce, but that does not prove it pays."
        ),
    },
}
