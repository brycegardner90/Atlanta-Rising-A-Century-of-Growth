"""
Script 01 — Population Data Collection
Project: Atlanta Rising: A Century of Growth

Collects decadal population data (1920–2020) for:
- Atlanta (focus city)
- Southern rivals: Charlotte, Nashville, Dallas, Miami, New Orleans
- Major US cities: NYC, Chicago, LA, Phoenix, Austin

Source: US Census Bureau historical population data
"""

import pandas as pd
import os

OUTPUT_PATH = "../data/raw/population_by_decade.csv"

# ──────────────────────────────────────────────
# HISTORICAL POPULATION DATA (Metro/City Level)
# Source: US Census Bureau Decennial Census
# Units: Thousands of people
# ──────────────────────────────────────────────

population_data = {
    "Year": [1920, 1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020],

    # --- FOCUS CITY ---
    "Atlanta":       [200, 270, 302, 432, 769, 1390, 1896, 2834, 4112, 5268, 6144],

    # --- SOUTHERN RIVALS ---
    "Charlotte":     [46,  82,  100, 134, 272,  409,  637,  996, 1330, 1758, 2660],
    "Nashville":     [118, 154, 167, 321, 400,  541,  737,  985, 1311, 1589, 2013],
    "Dallas":        [158, 260, 295, 614, 1083, 1556, 2931, 3885, 5161, 6372, 7637],
    "Miami":         [43,  111, 172, 495, 935,  1268, 1626, 3193, 3711, 5565, 6138],
    "New Orleans":   [387, 458, 494, 685, 845,  1046, 1187, 1239, 1338, 1167, 1271],

    # --- MAJOR US CITIES ---
    "New York":      [7457, 8875, 9275, 9559, 10694, 11572, 11410, 12866, 18977, 19568, 20140],
    "Chicago":       [2702, 3376, 3397, 3620,  5959,  6978,  7103,  7261,  9098,  9461,  9479],
    "Los Angeles":   [576,  1238, 1499, 3997,  6489,  9981, 11498, 14532, 16374, 18351, 18710],
    "Phoenix":       [29,   48,   65,   221,   664,  1037,  1509,  2122,  3252,  4193,  4948],
    "Austin":        [35,   53,   87,   160,   284,   360,   537,   846,  1249,  1716,  2295],
}

df = pd.DataFrame(population_data)
df["Year"] = df["Year"].astype(int)

# Melt to long format for easier SQL ingestion and Power BI use
df_long = df.melt(id_vars="Year", var_name="City", value_name="Population_Thousands")

# Add region classification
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
df_long["Category"] = df_long["City"].map(region_map)

# Calculate decade-over-decade growth %
df_long = df_long.sort_values(["City", "Year"]).reset_index(drop=True)
df_long["Pop_Growth_Pct"] = (
    df_long.groupby("City")["Population_Thousands"]
    .pct_change() * 100
).round(2)

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
df_long.to_csv(OUTPUT_PATH, index=False)

print(f"✅ Population data saved → {OUTPUT_PATH}")
print(f"   Rows: {len(df_long)} | Cities: {df_long['City'].nunique()} | Decades: {df_long['Year'].nunique()}")
print("\nSample (Atlanta):")
print(df_long[df_long["City"] == "Atlanta"].to_string(index=False))
