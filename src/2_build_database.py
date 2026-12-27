"""Step 2. Load the clean tables into a SQLite database and check them."""
import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATABASE = ROOT / "data" / "reskilling.db"


def main():
    DATABASE.unlink(missing_ok=True)
    with closing(sqlite3.connect(DATABASE)) as db:
        for path in sorted((ROOT / "data" / "clean").glob("*.csv")):
            table = pd.read_csv(path, dtype={"role_code": str, "group_code": str})
            table = table.convert_dtypes()  # Keep whole numbers whole, even in columns with empty cells
            table.to_sql(path.stem, db, index=False)
        db.executescript((ROOT / "sql" / "0_role_details.sql").read_text())

        def one(query):
            return db.execute(query).fetchone()[0]

        # The checks below stop the project if a table was joined or loaded incorrectly.
        industry = one("SELECT workers FROM industry_total")
        in_groups = one("SELECT SUM(workers) FROM job_groups")
        in_roles = one("SELECT SUM(workers) FROM role_details")
        roles = one("SELECT COUNT(*) FROM workforce")
        assert in_groups == industry, "The job groups do not add up to the industry"
        assert one("SELECT COUNT(*) FROM role_details") == roles, "Roles lost or repeated"
        assert in_roles == one("SELECT SUM(workers) FROM workforce"), "Workers lost or repeated"

        # Every number typed by hand must point to a source.
        unsourced = one("""
            SELECT COUNT(*) FROM (
                SELECT source_id FROM model_inputs
                UNION ALL SELECT source_id FROM cited_facts
                UNION ALL SELECT source_id FROM time_saved_ranges
            ) AS used
            LEFT JOIN sources ON sources.source_id = used.source_id
            WHERE sources.url IS NULL""")
        assert unsourced == 0, "A number has no source"

        print(f"Workers in the {roles} roles with a published count: {in_roles:,} of {industry:,} "
              f"({in_roles / industry:.1%})")


if __name__ == "__main__":
    main()
