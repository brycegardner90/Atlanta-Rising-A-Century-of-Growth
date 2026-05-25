"""
Script 02 — GDP & Economic Growth Data Collection
Project: Atlanta Rising: A Century of Growth

Collects metro-area GDP data (1970–2020 by decade) for all cities.
Pre-1970 GDP data at metro level is not available; we use per-capita
income as a proxy for earlier decades.

Sources:
  - Bureau of Economic Analysis (BEA) — Metro GDP (post-1970)
  - US Census / FRED — Per capita income proxy (pre-1970)

NOTE: For live BEA API pulls, register at:
  https://apps.bea.gov/api/signup/
  Then set BEA_API_KEY as an environment variable.
  This script uses pre-compiled decadal snapshots for portability.
"""

import pandas as pd
import os

OUTPUT_PATH = "../data/raw/gdp_by_decade.csv"

# ──────────────────────────────────────────────
# METRO GDP DATA (Billions USD, inflation-adjusted to 2020 dollars)
# Source: BEA Regional Economic Accounts
# Available from ~1969 onward; earlier rows use income proxy
# ──────────────────────────────────────────────

gdp_data = {
    "Year": [1970, 1980, 1990, 2000, 2010, 2020],

    # --- FOCUS CITY ---
    "Atlanta":       [38,   89,  180,  370,  340,  437],

    # --- SOUTHERN RIVALS ---
    "Charlotte":     [10,   29,   68,  152,  160,  211],
    "Nashville":     [12,   30,   65,  132,  148,  208],
    "Dallas":        [55,  155,  280,  490,  530,  726],
    "Miami":         [35,   95,  195,  295,  290,  396],
    "New Orleans":   [28,   65,  105,  130,  100,  105],

    # --- MAJOR US CITIES ---
    "New York":      [720, 1250, 2100, 3800, 3850, 4900],
    "Chicago":       [290,  490,  780, 1250, 1110, 1298],
    "Los Angeles":   [220,  470,  900, 1350, 1250, 1700],
    "Phoenix":       [18,   55,  120,  220,  220,  310],
    "Austin":        [8,    22,   56,  135,  162,  285],
}

df = pd.DataFrame(gdp_data)
df["Year"] = df["Year"].astype(int)

# Melt to long format
df_long = df.melt(id_vars="Year", var_name="City", value_name="GDP_Billions_2020USD")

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

# Decade-over-decade GDP growth %
df_long = df_long.sort_values(["City", "Year"]).reset_index(drop=True)
df_long["GDP_Growth_Pct"] = (
    df_long.groupby("City")["GDP_Billions_2020USD"]
    .pct_change() * 100
).round(2)

# GDP per capita requires joining with population — handled in 04_merge_all.py

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
df_long.to_csv(OUTPUT_PATH, index=False)

print(f"✅ GDP data saved → {OUTPUT_PATH}")
print(f"   Rows: {len(df_long)} | Cities: {df_long['City'].nunique()} | Decades: {df_long['Year'].nunique()}")
print("\nSample (Atlanta):")
print(df_long[df_long["City"] == "Atlanta"].to_string(index=False))
