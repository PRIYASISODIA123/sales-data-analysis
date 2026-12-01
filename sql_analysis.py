"""Step 2: Run the SQL queries in sql/queries.sql on the cleaned data (SQLite)."""
import re
import sqlite3
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CLEAN = ROOT / "data" / "processed" / "superstore_clean.csv"
QUERIES = ROOT / "sql" / "queries.sql"
TABLES = ROOT / "outputs" / "tables"


def read_queries() -> dict:
    text = QUERIES.read_text(encoding="utf-8")
    parts = re.split(r"^-- name:\s*(\S+)\s*$", text, flags=re.MULTILINE)
    # parts = [intro, name1, sql1, name2, sql2, ...]
    return {parts[i]: parts[i + 1].strip() for i in range(1, len(parts), 2)}


def main() -> dict:
    TABLES.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(CLEAN)
    results = {}
    with sqlite3.connect(":memory:") as conn:        # server install karne ki zaroorat nahi
        df.to_sql("sales", conn, index=False)
        for name, sql in read_queries().items():
            out = pd.read_sql_query(sql, conn)
            out.to_csv(TABLES / f"{name}.csv", index=False)
            results[name] = out
            print(f"\n=== {name} ===")
            print(out.to_string(index=False))
    return results


if __name__ == "__main__":
    main()
