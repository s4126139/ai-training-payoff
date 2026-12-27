"""Step 1. Download the public data and save small, clean tables in data/clean.

You only need this step to refresh the data. The clean tables are already in the project.
The Bureau of Labor Statistics asks download scripts to give a contact email, so run it like this:

    CONTACT_EMAIL=you@example.com uv run python src/1_prepare_data.py

Two tables are typed by hand from published reports, so this step leaves them alone:
model_inputs.csv and cited_facts.csv. docs/evidence.md shows where every number comes from.
"""
import os
import re
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
CLEAN = ROOT / "data" / "clean"

FINANCE = "52"  # Industry code for Finance and Insurance
SOURCES = {
    "pay_by_industry.zip": "https://www.bls.gov/oes/special-requests/oesm25in4.zip",
    "outlook.xlsx": "https://www.bls.gov/emp/ind-occ-matrix/ai-exposure-categories.xlsx",
}


def download():
    missing = {name: url for name, url in SOURCES.items() if not (RAW / name).exists()}
    contact = os.environ.get("CONTACT_EMAIL")
    if missing and not contact:
        raise SystemExit("Set CONTACT_EMAIL to your email address before downloading. See the top of this file.")
    for name, url in missing.items():
        print(f"Downloading {name}")
        request = urllib.request.Request(url, headers={"User-Agent": f"ai-training-project (contact: {contact})"})
        with urllib.request.urlopen(request, timeout=120) as response:
            (RAW / name).write_bytes(response.read())


def friendly_name(title):
    """Turn 'Managers, All Other' into 'Other managers'."""
    match = re.fullmatch(r"(.+), All Other", title)
    return f"Other {match[1].lower()}" if match else title


def whole_numbers(column):
    """BLS prints a symbol instead of a number when it hides a value. Leave those cells empty."""
    return pd.to_numeric(column, errors="coerce").astype("Int64")


def pay():
    """Workers and pay in finance and insurance: the industry total, the 22 job groups and every role."""
    with zipfile.ZipFile(RAW / "pay_by_industry.zip") as archive:
        with archive.open("oesm25in4/natsector_M2025_dl.xlsx") as file:
            table = pd.read_excel(file, dtype=str)
    table = table[table["NAICS"] == FINANCE]
    table = pd.DataFrame({
        "level": table["O_GROUP"],
        "role_code": table["OCC_CODE"],
        "group_code": table["OCC_CODE"].str[:2],
        "name": table["OCC_TITLE"],
        "workers": whole_numbers(table["TOT_EMP"]),
        "mean_pay": whole_numbers(table["A_MEAN"]),
        "median_pay": whole_numbers(table["A_MEDIAN"]),
    })
    total = table[table["level"] == "total"][["name", "workers", "mean_pay", "median_pay"]]
    total = total.assign(name="Finance and Insurance").rename(columns={"name": "industry"})

    groups = table[table["level"] == "major"].rename(columns={"name": "group_name"})
    groups["group_name"] = groups["group_name"].str.removesuffix(" Occupations")
    groups = groups[["group_code", "group_name", "workers", "mean_pay", "median_pay"]]

    roles = table[table["level"] == "detailed"].rename(columns={"name": "role_name"})
    roles["role_name"] = roles["role_name"].map(friendly_name)
    roles = roles[["role_code", "role_name", "group_code", "workers", "median_pay"]]
    return total, groups, roles.dropna(subset=["workers"])


def outlook(role_codes):
    table = pd.read_excel(RAW / "outlook.xlsx", header=1).iloc[:, [1, 2, 3, 4, 5, 12]]
    table.columns = ["role_code", "us_jobs_2025", "us_jobs_2035", "change", "growth_pct", "bls_ai_exposure"]
    table = table[table["role_code"].isin(role_codes)].copy()
    numbers = ["us_jobs_2025", "us_jobs_2035", "change", "growth_pct"]
    table[numbers] = table[numbers].astype(float)

    # The BLS handbook rounds growth to a whole percent before it picks its wording.
    # A published 4.5% can be 4.46% underneath, so use the job counts to settle a tie.
    is_tie = (table["growth_pct"].abs() * 10).round() % 10 == 5
    exact = 100 * table["change"] / table["us_jobs_2025"]
    table["growth_rounded"] = table["growth_pct"].where(~is_tie, exact).round().astype(int)

    for column in ["us_jobs_2025", "us_jobs_2035"]:
        table[column] = (table[column] * 1000).round().astype(int)
    return table[["role_code", "us_jobs_2025", "us_jobs_2035", "growth_pct", "growth_rounded", "bls_ai_exposure"]]


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    CLEAN.mkdir(parents=True, exist_ok=True)
    download()
    industry_total, job_groups, workforce = pay()
    tables = {
        "industry_total": industry_total,
        "job_groups": job_groups,
        "workforce": workforce,
        "outlook": outlook(workforce["role_code"]),
    }
    for name, table in tables.items():
        table.to_csv(CLEAN / f"{name}.csv", index=False)
        print(f"{name}: {len(table):,} rows")


if __name__ == "__main__":
    main()
