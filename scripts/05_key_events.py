"""
Script 05 — Key Events Annotation Data
Project: Atlanta Rising: A Century of Growth

Creates a CSV of historical events to overlay on charts in Power BI.
These annotations mark the economic inflection points in Atlanta's growth story.
"""

import pandas as pd
import os

OUTPUT_PATH = "../data/cleaned/atlanta_key_events.csv"

events = [
    # Year, Event, Category, Impact
    {"Year": 1929, "Event": "Great Depression begins",             "Category": "National Economic", "Impact": "Negative"},
    {"Year": 1936, "Event": "Delta Air Lines HQ moves to Atlanta", "Category": "Corporate",         "Impact": "Positive"},
    {"Year": 1945, "Event": "Post-WWII economic boom",             "Category": "National Economic", "Impact": "Positive"},
    {"Year": 1961, "Event": "Atlanta airport major expansion",     "Category": "Infrastructure",    "Impact": "Positive"},
    {"Year": 1964, "Event": "Civil Rights Act — Atlanta as hub",   "Category": "Social/Political",  "Impact": "Positive"},
    {"Year": 1968, "Event": "MLK assassination — unrest & impact", "Category": "Social/Political",  "Impact": "Mixed"},
    {"Year": 1974, "Event": "Maynard Jackson elected (1st Black mayor)", "Category": "Social/Political", "Impact": "Positive"},
    {"Year": 1980, "Event": "CNN founded in Atlanta (Turner)",     "Category": "Corporate",         "Impact": "Positive"},
    {"Year": 1981, "Event": "Hartsfield becomes world's busiest airport", "Category": "Infrastructure", "Impact": "Positive"},
    {"Year": 1991, "Event": "Atlanta selected for 1996 Olympics",  "Category": "Mega Event",        "Impact": "Positive"},
    {"Year": 1994, "Event": "Olympic construction boom begins",    "Category": "Mega Event",        "Impact": "Positive"},
    {"Year": 1996, "Event": "Summer Olympics hosted in Atlanta",   "Category": "Mega Event",        "Impact": "Positive"},
    {"Year": 2000, "Event": "Dot-com boom peaks",                  "Category": "National Economic", "Impact": "Positive"},
    {"Year": 2002, "Event": "Dot-com bust — metro slowdown",       "Category": "National Economic", "Impact": "Negative"},
    {"Year": 2005, "Event": "Film/TV tax incentives enacted (GA)",  "Category": "Policy",           "Impact": "Positive"},
    {"Year": 2008, "Event": "Financial crisis — Atlanta hit hard",  "Category": "National Economic", "Impact": "Negative"},
    {"Year": 2012, "Event": "Hollywood South — film industry surges", "Category": "Corporate",     "Impact": "Positive"},
    {"Year": 2017, "Event": "Amazon HQ2 bid — Atlanta finalist",   "Category": "Corporate",        "Impact": "Positive"},
    {"Year": 2019, "Event": "Microsoft, Google expand ATL offices", "Category": "Corporate",       "Impact": "Positive"},
    {"Year": 2020, "Event": "COVID-19 pandemic",                   "Category": "National Economic", "Impact": "Negative"},
    {"Year": 2021, "Event": "Remote work drives migration to ATL", "Category": "Demographic",      "Impact": "Positive"},
]

df_events = pd.DataFrame(events)
df_events = df_events.sort_values("Year").reset_index(drop=True)

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
df_events.to_csv(OUTPUT_PATH, index=False)

print(f"✅ Key events data saved → {OUTPUT_PATH}")
print(f"   Total events: {len(df_events)}")
print(f"\nEvent categories: {df_events['Category'].unique()}")
print(f"\nFull event list:")
print(df_events.to_string(index=False))
