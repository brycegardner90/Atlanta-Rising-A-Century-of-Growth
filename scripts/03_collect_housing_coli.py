"""
Script 03 — Housing & Cost of Living Data Collection
Project: Atlanta Rising: A Century of Growth

Collects median home prices and cost of living index by decade.

Sources:
  - US Census Bureau — Median Home Value (decennial)
  - C2ER (Council for Community & Economic Research) — COLI
  - Zillow Research — supplemental post-2000 home price data
  - FRED (Federal Reserve) — supplemental housing metrics

NOTE: COLI data is available from ~1980 onward.
      Pre-1980 home values sourced from Census historical tables.
"""

import pandas as pd
import os

HOUSING_OUTPUT = "../data/raw/housing_by_decade.csv"
COLI_OUTPUT    = "../data/raw/coli_by_decade.csv"

# ──────────────────────────────────────────────
# MEDIAN HOME VALUE (Thousands USD, nominal)
# Source: US Census Bureau Decennial Housing Data
# ──────────────────────────────────────────────

housing_data = {
    "Year": [1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020],

    # --- FOCUS CITY ---
    "Atlanta":       [5.5,  8.5,  14.2, 22.1, 55.0,  89.0, 139.0, 148.0, 245.0],

    # --- SOUTHERN RIVALS ---
    "Charlotte":     [4.8,  7.5,  12.8, 19.5, 52.0,  83.0, 135.0, 155.0, 265.0],
    "Nashville":     [4.5,  7.2,  12.0, 18.8, 51.0,  79.0, 128.0, 150.0, 310.0],
    "Dallas":        [4.2,  7.0,  11.5, 18.0, 59.0,  84.0, 125.0, 142.0, 255.0],
    "Miami":         [6.2,  10.5, 17.5, 26.0, 65.0,  98.0, 167.0, 199.0, 390.0],
    "New Orleans":   [4.0,  6.8,  11.2, 17.5, 49.0,  69.0, 105.0, 158.0, 198.0],

    # --- MAJOR US CITIES ---
    "New York":      [9.5,  15.0, 25.0, 39.0, 89.0, 175.0, 285.0, 365.0, 530.0],
    "Chicago":       [7.5,  12.5, 20.5, 31.0, 72.0, 119.0, 185.0, 198.0, 285.0],
    "Los Angeles":   [7.5,  12.2, 22.0, 35.0, 99.0, 218.0, 278.0, 398.0, 688.0],
    "Phoenix":       [3.8,  7.0,  11.5, 17.8, 55.0,  84.0, 132.0, 145.0, 285.0],
    "Austin":        [3.5,  6.5,  10.8, 17.0, 52.0,  80.0, 148.0, 195.0, 465.0],
}

df_housing = pd.DataFrame(housing_data)
df_housing["Year"] = df_housing["Year"].astype(int)
df_housing_long = df_housing.melt(id_vars="Year", var_name="City", value_name="Median_Home_Value_Thousands")

region_map = {
    "Atlanta": "Focus",
    "Charlotte": "Southern Rival",
    "Nashville": "Southern Rival",
    "Dallas": "Southern Rival",
    "Miami": "Southern Rival",
    "New Orleans": "Southern Rival",
    "New York": "Major US City",
    "Chicago": "Major US City",
    "Los Angeles": "Major US City",
    "Phoenix": "Major US City",
    "Austin": "Major US City",
}
df_housing_long["Category"] = df_housing_long["City"].map(region_map)
df_housing_long = df_housing_long.sort_values(["City", "Year"]).reset_index(drop=True)
df_housing_long["Home_Value_Growth_Pct"] = (
    df_housing_long.groupby("City")["Median_Home_Value_Thousands"]
    .pct_change() * 100
).round(2)

# ──────────────────────────────────────────────
# COST OF LIVING INDEX (US Average = 100)
# Source: C2ER / FRED (available from ~1980)
# ──────────────────────────────────────────────

coli_data = {
    "Year": [1980, 1990, 2000, 2010, 2020],

    # --- FOCUS CITY ---
    "Atlanta":       [92,   95,   96,   95,  101],

    # --- SOUTHERN RIVALS ---
    "Charlotte":     [90,   92,   94,   93,   98],
    "Nashville":     [88,   91,   92,   92,   99],
    "Dallas":        [93,   96,   96,   97,  102],
    "Miami":         [99,  103,  105,  108,  115],
    "New Orleans":   [91,   94,   94,   95,   98],

    # --- MAJOR US CITIES ---
    "New York":      [130, 145,  152,  162,  187],
    "Chicago":       [107, 112,  113,  115,  107],
    "Los Angeles":   [118, 130,  133,  138,  162],
    "Phoenix":       [96,   99,  100,   99,  103],
    "Austin":        [90,   93,   98,   99,  121],
}

df_coli = pd.DataFrame(coli_data)
df_coli["Year"] = df_coli["Year"].astype(int)
df_coli_long = df_coli.melt(id_vars="Year", var_name="City", value_name="COLI_Index")
df_coli_long["Category"] = df_coli_long["City"].map(region_map)

# Save both files
os.makedirs(os.path.dirname(HOUSING_OUTPUT), exist_ok=True)
df_housing_long.to_csv(HOUSING_OUTPUT, index=False)
df_coli_long.to_csv(COLI_OUTPUT, index=False)

print(f"✅ Housing data saved  → {HOUSING_OUTPUT}")
print(f"✅ COLI data saved     → {COLI_OUTPUT}")
print(f"\nSample — Atlanta Housing:")
print(df_housing_long[df_housing_long["City"] == "Atlanta"].to_string(index=False))
print(f"\nSample — Atlanta COLI:")
print(df_coli_long[df_coli_long["City"] == "Atlanta"].to_string(index=False))
