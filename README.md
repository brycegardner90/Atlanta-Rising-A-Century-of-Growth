# Atlanta Rising: A Century of Growth

A data analysis project tracking Atlanta's growth from 1920–2020, benchmarked against 10 US cities. Built with Python, SQLite, and Power BI to examine population, GDP, housing costs, and cost of living across decades — revealing Atlanta's rise as one of America's top economic destinations.

---

## Dashboard Preview

### Page 1 — Atlanta's Century
![Atlanta's Century](screenshots/Atlanta_Century.png)

### Page 2 — Southern Showdown
![Southern Showdown](screenshots/Southern_Showdown.png)

### Page 3 — National Context
![National Context](screenshots/National_Context.png)

### Page 4 — The Intersection
![The Intersection](screenshots/The_Intersection.png)

---

## Tools Used
| Tool | Purpose |
|---|---|
| Python | Data collection, cleaning, and merging |
| SQLite | Database storage and querying |
| DB Browser for SQLite | SQL query interface |
| Power BI Desktop | Interactive dashboard and visualizations |

---

## Project Structure
```
atlanta_project/
├── data/
│   └── cleaned/                    # Merged master datasets
│       ├── atlanta_master.csv
│       └── atlanta_key_events.csv
├── scripts/
│   ├── 01_collect_population.py    # Population data (1920–2020)
│   ├── 02_collect_gdp.py           # GDP data (1970–2020)
│   ├── 03_collect_housing_coli.py  # Housing & cost of living data
│   ├── 04_merge_all.py             # Merges all datasets → master CSV
│   ├── 05_key_events.py            # Historical events annotation data
│   └── 06_build_database.py        # Builds SQLite database from CSVs
├── sql/
│   └── atlanta_queries.sql         # 10 analytical SQL queries
├── screenshots/                    # Dashboard page screenshots
│   ├── Atlanta_Century.png
│   ├── Southern_Showdown.png
│   ├── National_Context.png
│   └── The_Intersection.png
├── Atlanta_Analysis.pbix           # Power BI dashboard file
└── README.md
```

---

## Cities Analyzed
| City | Category |
|---|---|
| Atlanta | Focus City |
| Charlotte, Nashville, Dallas, Miami, New Orleans | Southern Rivals |
| New York, Chicago, Los Angeles, Phoenix, Austin | Major US Cities |

---

## Data Sources
| Metric | Source | Years Available |
|---|---|---|
| Population | US Census Bureau (Decennial Census) | 1920–2020 |
| Metro GDP | Bureau of Economic Analysis (BEA) | 1970–2020 |
| Median Home Value | US Census Bureau Housing Data | 1940–2020 |
| Cost of Living Index | C2ER / FRED | 1980–2020 |

> **Note on NULLs:** Some earlier decades contain NULL values for GDP, COLI, and housing. This is intentional — federal tracking of these metrics at the metro level did not exist before certain years. NULLs represent missing data, not zero values.

---

## How to Run

### Requirements
```powershell
pip install pandas
```

### Step 1 — Python Scripts
Run scripts in order from the `/scripts` directory:
```powershell
python 01_collect_population.py
python 02_collect_gdp.py
python 03_collect_housing_coli.py
python 04_merge_all.py
python 05_key_events.py
python 06_build_database.py
```
> Scripts must run in order. Script 04 depends on outputs from 01–03.

### Step 2 — SQL Queries
1. Open **DB Browser for SQLite**
2. File → Open Database → select `sql/atlanta_db.sqlite`
3. Click the **Execute SQL** tab
4. Open `sql/atlanta_queries.sql` and run any of the 10 queries

### Step 3 — Power BI Dashboard
1. Open **Power BI Desktop**
2. Open `Atlanta_Analysis.pbix`
3. If prompted to refresh data, point to the `data/cleaned/` folder

---

## SQL Queries Included
| Query | Description |
|---|---|
| 01 | Atlanta's full 100-year story by decade |
| 02 | 2020 snapshot — all cities ranked by population |
| 03 | Population growth race — Atlanta vs Southern rivals |
| 04 | GDP growth comparison — Atlanta vs Southern rivals |
| 05 | Housing affordability ranking (2020) |
| 06 | Atlanta's biggest growth decades ranked |
| 07 | Cost of living over time — Southern cities |
| 08 | Key events joined with Atlanta's economic metrics |
| 09 | New Orleans vs Atlanta — the divergence story |
| 10 | Atlanta's population rank over time |

---

## Power BI Dashboard Pages
| Page | Content |
|---|---|
| Atlanta's Century | 100-year population & GDP line charts + key events timeline |
| Southern Showdown | Atlanta vs Charlotte, Nashville, Dallas, Miami, New Orleans |
| National Context | Atlanta vs NYC, Chicago, LA, Phoenix, Austin |
| The Intersection | Population vs GDP vs housing costs overlaid |

---

## Key Findings
- Atlanta's population grew **30x** from 1920 (200k) to 2020 (6.1M)
- Atlanta ranks **#2 in GDP** among Southern rivals, behind only Dallas
- Atlanta's 2020 Cost of Living Index is **101** — nearly identical to the US average, while NYC sits at 187
- Atlanta's median home value ($245k) is less than **half** of NYC ($530k) and a **third** of LA ($688k)
- Nashville's housing affordability ratio surged to **9x income** by 2020 — the most dramatic affordability collapse among Southern cities
- New Orleans is the cautionary tale — flat population, lowest GDP, and a stagnant economy despite being the oldest major Southern city
- Atlanta's GDP dipped visibly in 2010 — the 2008 financial crisis impact clearly visible in the data

---

## Author
Bryce Gardner
- GitHub: [brycegardner90](https://github.com/brycegardner90)
- LinkedIn: [Bryce Gardner](https://www.linkedin.com/in/bryce-gardner-16a889183)
