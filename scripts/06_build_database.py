"""
Script 06 — Build SQLite Database
Project: Atlanta Rising: A Century of Growth

Creates atlanta_db.sqlite and loads all 6 CSVs as tables.
Run this script once to set up the database.

Output: ../sql/atlanta_db.sqlite
"""

import pandas as pd
import sqlite3
import os

# ── PATHS ─────────────────────────────────────
RAW         = "../data/raw"
CLEANED     = "../data/cleaned"
DB_PATH     = "../sql/atlanta_db.sqlite"

# ── TABLE DEFINITIONS ─────────────────────────
tables = {
    "population": f"{RAW}/population_by_decade.csv",
    "gdp":        f"{RAW}/gdp_by_decade.csv",
    "housing":    f"{RAW}/housing_by_decade.csv",
    "coli":       f"{RAW}/coli_by_decade.csv",
    "master":     f"{CLEANED}/atlanta_master.csv",
    "key_events": f"{CLEANED}/atlanta_key_events.csv",
}

# ── BUILD DATABASE ────────────────────────────
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

conn = sqlite3.connect(DB_PATH)
print(f"📂 Connected to database → {DB_PATH}\n")

for table_name, csv_path in tables.items():
    df = pd.read_csv(csv_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    print(f"✅ Loaded table '{table_name}' → {len(df)} rows, {len(df.columns)} columns")

conn.close()

print(f"\n🎉 Database ready! Open atlanta_db.sqlite in DB Browser for SQLite.")
print(f"   Location: {os.path.abspath(DB_PATH)}")
