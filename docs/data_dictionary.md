# Data dictionary

The database is `data/reskilling.db`. Step 2 builds it from the files in `data/clean`, one table per file. The codes in brackets, such as (D1), point to [evidence.md](evidence.md).

## Downloaded data

### industry_total

One row for all of US finance and insurance. Source: US Bureau of Labor Statistics (BLS), May 2025 (D1).

| Column | Meaning |
| --- | --- |
| `industry` | Industry name |
| `workers` | Number of workers |
| `mean_pay` | Average yearly pay in US dollars |
| `median_pay` | Middle yearly pay in US dollars. Half of workers earn more and half earn less |

### job_groups

One row for each of the 22 broad job groups in finance and insurance (D1).

| Column | Meaning |
| --- | --- |
| `group_code` | Two-digit code. It links this table to `workforce` |
| `group_name` | Name of the group, such as "Management" |
| `workers`, `mean_pay`, `median_pay` | Same as above. Pay is empty for one group because BLS hides it |

### workforce

One row for each job role in finance and insurance (D1).

| Column | Meaning |
| --- | --- |
| `role_code` | The government's code for the role. It links this table to `outlook` |
| `role_name` | Role title |
| `group_code` | First two digits of the role code, which identify the job group |
| `workers` | Number of workers in the industry |
| `median_pay` | Middle yearly pay in US dollars. Empty when BLS hides it |

### outlook

One row for each role. Source: BLS projections, 2025 to 2035 (D2). These cover the whole US economy, not just finance.

| Column | Meaning |
| --- | --- |
| `role_code` | Role code |
| `us_jobs_2025`, `us_jobs_2035` | US jobs in 2025, and the number expected in 2035 |
| `growth_pct` | Expected change, in percent |
| `growth_rounded` | The same change as a whole percent, which BLS uses to choose its wording (D4) |
| `bls_ai_exposure` | How exposed the role is to AI compared with other roles: Low, Moderate, High or Very high. It does not mean job loss (D3) |

## Tables typed by hand from published reports

### model_inputs

Every number used in the business case. One row for each setting of each input.

| Column | Meaning |
| --- | --- |
| `name` | Input name used in the code, such as `course_hours` |
| `label` | Input name in plain English |
| `setting` | Where this value comes from, in a few words |
| `value`, `unit` | The number and what it measures |
| `is_base` | 1 for the setting used in the base case, 0 for the others |
| `source_id` | Entry in [evidence.md](evidence.md) |

### cited_facts

Numbers quoted about the problem and the pilot. Columns: `name`, `label`, `value`, `unit` and `source_id`, with the same meanings as above.

### time_saved_ranges

The low and high end of two published estimates of extra time saved. They show how uncertain each estimate is.

| Column | Meaning |
| --- | --- |
| `source_id` | Entry in [evidence.md](evidence.md) |
| `estimate` | Which study it is |
| `low_minutes`, `high_minutes` | Ends of the range, in extra minutes saved per week |
| `is_approximate` | 1 if we read the numbers from a chart, 0 if not |
| `note` | How the range is used |

### sources

One row for each entry in [evidence.md](evidence.md). Columns: `source_id`, `organization`, `title`, `date` and `url`.

## role_details (view)

A view is a saved query. This one joins `workforce`, `job_groups` and `outlook` into one row per role. It adds one column:

- `growth_wording`: the BLS handbook's own words for the expected change, such as "Decline" or "Faster than average" (D4)

## Results by job group

`outputs/tables/3_very_high_exposure_by_group.csv` and the `groups` part of `outputs/results.json` add these columns to the job groups:

| Column | Meaning |
| --- | --- |
| `counted_workers` | Workers in roles with a published count. It can be lower than `workers`, because BLS hides some small roles |
| `very_high_workers` | Counted workers in roles that BLS rates "Very high" for AI exposure |
| `very_high_share_pct` | `very_high_workers` as a percent of `counted_workers`, not of the whole group |

## Coverage

- The industry has 6,281,650 workers. The 22 job groups add up to that number exactly.
- The industry has 276 roles. BLS hides the worker count for 18 of them, which leaves 258.
- Those 258 roles hold 6,272,100 workers, or 99.8% of the industry.
- Every one of the 258 roles has a growth projection and an AI exposure category.
