"""
Script 04 — Merge All Datasets → Master CSV
Project: Atlanta Rising: A Century of Growth

Joins population, GDP, housing, and COLI data into a single
master DataFrame. Also calculates:
  - GDP per capita
  - Affordability ratio (median home value / median income proxy)
  - Population rank per decade

Output: ../data/cleaned/atlanta_master.csv
"""

import pandas as pd
import os

# ── INPUT PATHS ──────────────────────────────
POP_PATH     = "../data/raw/population_by_decade.csv"
GDP_PATH     = "../data/raw/gdp_by_decade.csv"
HOUSING_PATH = "../data/raw/housing_by_decade.csv"
COLI_PATH    = "../data/raw/coli_by_decade.csv"

# ── OUTPUT PATH ──────────────────────────────
OUTPUT_PATH  = "../data/cleaned/atlanta_master.csv"

# ── LOAD DATA ────────────────────────────────
print("Loading raw data files...")
df_pop     = pd.read_csv(POP_PATH)
df_gdp     = pd.read_csv(GDP_PATH)
df_housing = pd.read_csv(HOUSING_PATH)
df_coli    = pd.read_csv(COLI_PATH)

# ── MERGE ────────────────────────────────────
# Start with population (widest year range)
df = df_pop.copy()

# Merge GDP (1970–2020 only)
df = df.merge(
    df_gdp[["Year", "City", "GDP_Billions_2020USD", "GDP_Growth_Pct"]],
    on=["Year", "City"],
    how="left"
)

# Merge housing (1940–2020)
df = df.merge(
    df_housing[["Year", "City", "Median_Home_Value_Thousands", "Home_Value_Growth_Pct"]],
    on=["Year", "City"],
    how="left"
)

# Merge COLI (1980–2020)
df = df.merge(
    df_coli[["Year", "City", "COLI_Index"]],
    on=["Year", "City"],
    how="left"
)

# ── CALCULATED FIELDS ────────────────────────

# GDP per capita (GDP in billions → dollars / population in thousands → people)
df["GDP_Per_Capita_2020USD"] = (
    (df["GDP_Billions_2020USD"] * 1_000_000_000) /
    (df["Population_Thousands"] * 1_000)
).round(0)

# Affordability Ratio: home value as a multiple of ~annual income proxy
# Using home value / (GDP per capita * 0.65) as income approximation
df["Affordability_Ratio"] = (
    (df["Median_Home_Value_Thousands"] * 1000) /
    (df["GDP_Per_Capita_2020USD"] * 0.65)
).round(2)

# Population rank per decade (lower = larger city)
df["Pop_Rank_By_Decade"] = df.groupby("Year")["Population_Thousands"].rank(
    ascending=False, method="min"
).astype("Int64")

# Sort cleanly
df = df.sort_values(["City", "Year"]).reset_index(drop=True)

# ── SAVE ─────────────────────────────────────
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
df.to_csv(OUTPUT_PATH, index=False)

print(f"\n✅ Master dataset saved → {OUTPUT_PATH}")
print(f"   Total rows : {len(df)}")
print(f"   Cities     : {df['City'].nunique()}")
print(f"   Columns    : {list(df.columns)}")

print("\n── Atlanta Summary ──────────────────────────────────────────────────")
atlanta_cols = [
    "Year", "Population_Thousands", "Pop_Growth_Pct",
    "GDP_Billions_2020USD", "GDP_Growth_Pct",
    "Median_Home_Value_Thousands", "COLI_Index",
    "GDP_Per_Capita_2020USD", "Affordability_Ratio", "Pop_Rank_By_Decade"
]
print(df[df["City"] == "Atlanta"][atlanta_cols].to_string(index=False))

print("\n── 2020 Snapshot — All Cities ───────────────────────────────────────")
snap_cols = ["City", "Category", "Population_Thousands", "GDP_Billions_2020USD",
             "Median_Home_Value_Thousands", "COLI_Index", "Pop_Rank_By_Decade"]
print(df[df["Year"] == 2020][snap_cols].sort_values("Population_Thousands", ascending=False).to_string(index=False))
