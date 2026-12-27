"""Step 3. Answer the SQL questions, run the business case and save everything in outputs/results.json."""
import itertools
import json
import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd

from model import break_even_course_hours, business_case, people_per_group

ROOT = Path(__file__).resolve().parent.parent
TABLES = ROOT / "outputs" / "tables"


def answer_questions(db):
    """Run the five numbered SQL files and save each answer as a table."""
    answers = {}
    for path in sorted((ROOT / "sql").glob("[1-9]_*.sql")):
        answers[path.stem] = pd.read_sql(path.read_text(), db).convert_dtypes()
        answers[path.stem].to_csv(TABLES / f"{path.stem}.csv", index=False)
    return answers


def records(table):
    """Turn a table into a list of rows that JSON can store. Empty cells become null."""
    return json.loads(table.to_json(orient="records"))


def read_inputs(db):
    """Group the settings under the input they belong to."""
    inputs = {}
    for row in records(pd.read_sql("SELECT * FROM model_inputs", db)):
        entry = inputs.setdefault(row["name"], {"label": row["label"], "unit": row["unit"], "settings": []})
        entry["settings"].append({"setting": row["setting"], "value": row["value"],
                                  "is_base": bool(row["is_base"]), "source_id": row["source_id"]})
    return inputs


def base_values(inputs):
    values = {}
    for name, entry in inputs.items():
        [values[name]] = [s["value"] for s in entry["settings"] if s["is_base"]]  # Exactly one base per input
    return values


def one_at_a_time(inputs, base):
    """Change one input to another sourced setting and keep the rest at the base."""
    return [
        {"input": name, "label": entry["label"], "unit": entry["unit"], **setting,
         **business_case(**{**base, name: setting["value"]})}
        for name, entry in inputs.items()
        for setting in entry["settings"] if not setting["is_base"]
    ]


def all_combinations(inputs):
    """Try every mix of sourced settings, from the best result to the worst."""
    choices = [[s["value"] for s in entry["settings"]] for entry in inputs.values()]
    cases = []
    for mix in itertools.product(*choices):
        values = dict(zip(inputs, mix))
        cases.append({"values": values, **business_case(**values)})
    # Mixes with no time saved all return $0, so break-even minutes settle the ties
    return sorted(cases, key=lambda case: (-case["back_per_dollar"], case["break_even_minutes"]))


def by_time_saved(inputs, combinations):
    """Count the mixes that pay back for each time-saved setting, since studies disagree most on that input."""
    rows = []
    for setting in inputs["minutes_saved_per_week"]["settings"]:
        cases = [c for c in combinations if c["values"]["minutes_saved_per_week"] == setting["value"]]
        rows.append({**setting, "number_tested": len(cases),
                     "number_paying_back": sum(c["back_per_dollar"] >= 1 for c in cases),
                     "best": cases[0], "worst": cases[-1]})  # The mixes are already sorted from best to worst
    return sorted(rows, key=lambda row: row["value"])


def value_ranges(ranges, base):
    """What the low and high end of a published range are worth, with the other inputs at the base."""
    rows = []
    for row in ranges:
        low = business_case(**{**base, "minutes_saved_per_week": row["low_minutes"]})
        high = business_case(**{**base, "minutes_saved_per_week": row["high_minutes"]})
        rows.append({**row, "is_approximate": bool(row["is_approximate"]),
                     "low_benefit": low["benefit"], "high_benefit": high["benefit"],
                     "low_back_per_dollar": low["back_per_dollar"], "high_back_per_dollar": high["back_per_dollar"]})
    return rows


def main():
    TABLES.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(ROOT / "data" / "reskilling.db")) as db:
        answers = answer_questions(db)
        inputs = read_inputs(db)
        roles = pd.read_sql("SELECT * FROM role_details ORDER BY workers DESC, role_code", db).convert_dtypes()
        industry = pd.read_sql("SELECT * FROM industry_total", db)
        facts = {row["name"]: row for row in records(pd.read_sql("SELECT * FROM cited_facts", db))}
        ranges = records(pd.read_sql("SELECT * FROM time_saved_ranges", db))
        sources = records(pd.read_sql("SELECT * FROM sources", db))

    base = base_values(inputs)
    base_case = business_case(**base)
    combinations = all_combinations(inputs)
    fact = {name: row["value"] for name, row in facts.items()}
    results = {
        "inputs": inputs,
        "base": {
            "values": base,
            **base_case,
            "break_even_course_hours": break_even_course_hours(
                base_case["benefit"], base["hourly_cost"], base["learning_cost_per_hour"], base["license_per_year"]),
        },
        "one_at_a_time": one_at_a_time(inputs, base),
        "time_saved_ranges": value_ranges(ranges, base),
        "combinations": {
            "all_favourable": combinations[0],
            "all_unfavourable": combinations[-1],
            "number_tested": len(combinations),
            "by_time_saved": by_time_saved(inputs, combinations),
            "pays_back": [case for case in combinations if case["back_per_dollar"] >= 1],
        },
        "industry": {**records(industry)[0],
                     "workers_in_roles": int(roles["workers"].sum()), "roles": len(roles)},
        "groups": records(answers["3_very_high_exposure_by_group"]),
        "roles": records(roles),
        "exposure_by_growth": records(answers["4_exposure_by_growth"]),
        "problem": {name: row for name, row in facts.items() if name.startswith("training_")},
        "pilot": {
            "facts": {name: row for name, row in facts.items() if not name.startswith("training_")},
            "formula": "people per group = 2 x (z_significance + z_power)^2 / (effect in standard deviations)^2",
            "worked_check": {
                "effect_sd": fact["bbva_effect_sd"],
                "people_per_group": people_per_group(fact["bbva_effect_sd"], fact["z_significance"], fact["z_power"]),
                "note": "Before allowing for people being grouped in branches",
                "source_id": "T7",
            },
            "cost_example": {
                "people": fact["bbva_people_per_group"],
                "cost_per_person": base_case["cost"],
                "total_cost": fact["bbva_people_per_group"] * base_case["cost"],
                "note": "Trained group only, at base-case cost",
                "source_id": "T8",
            },
        },
        "sources": {row.pop("source_id"): row for row in sources},
    }
    (ROOT / "outputs" / "results.json").write_text(json.dumps(results, indent=1, ensure_ascii=False))

    print(f"Break-even in the base case: {base_case['break_even_minutes']:.1f} extra minutes a week")
    print("Back per $1 for each estimate of extra time saved, with the other inputs at the base:")
    for row in results["combinations"]["by_time_saved"]:
        case = business_case(**{**base, "minutes_saved_per_week": row["value"]})
        print(f"  {row['value']:5.1f} minutes: ${case['back_per_dollar']:.2f}  ({row['setting']})")


if __name__ == "__main__":
    main()
