-- ============================================================
-- Atlanta Rising: A Century of Growth
-- SQL Query Scripts for DB Browser for SQLite
-- ============================================================
-- HOW TO USE:
-- 1. Open DB Browser for SQLite
-- 2. File → Open Database → select atlanta_db.sqlite
-- 3. Click "Execute SQL" tab
-- 4. Copy/paste any query below and hit Run (F5)
-- ============================================================


-- ──────────────────────────────────────────────────────────
-- QUERY 01: Atlanta's Full 100-Year Story
-- Population, GDP, housing, and affordability by decade
-- ──────────────────────────────────────────────────────────
SELECT
    Year,
    Population_Thousands,
    ROUND(Pop_Growth_Pct, 1)            AS Pop_Growth_Pct,
    GDP_Billions_2020USD,
    ROUND(GDP_Growth_Pct, 1)            AS GDP_Growth_Pct,
    Median_Home_Value_Thousands,
    COLI_Index,
    GDP_Per_Capita_2020USD,
    Affordability_Ratio,
    Pop_Rank_By_Decade
FROM master
WHERE City = 'Atlanta'
ORDER BY Year;


-- ──────────────────────────────────────────────────────────
-- QUERY 02: 2020 Snapshot — All Cities Ranked by Population
-- ──────────────────────────────────────────────────────────
SELECT
    Pop_Rank_By_Decade                  AS Rank,
    City,
    Category,
    Population_Thousands,
    GDP_Billions_2020USD,
    Median_Home_Value_Thousands,
    COLI_Index,
    GDP_Per_Capita_2020USD,
    Affordability_Ratio
FROM master
WHERE Year = 2020
ORDER BY Pop_Rank_By_Decade;


-- ──────────────────────────────────────────────────────────
-- QUERY 03: Population Growth Race — Atlanta vs Southern Rivals
-- Who grew fastest each decade?
-- ──────────────────────────────────────────────────────────
SELECT
    Year,
    City,
    Population_Thousands,
    ROUND(Pop_Growth_Pct, 1)            AS Pop_Growth_Pct
FROM master
WHERE Category IN ('Focus', 'Southern Rival')
ORDER BY Year, Pop_Growth_Pct DESC;


-- ──────────────────────────────────────────────────────────
-- QUERY 04: Atlanta vs Southern Rivals — GDP Growth
-- ──────────────────────────────────────────────────────────
SELECT
    Year,
    City,
    GDP_Billions_2020USD,
    ROUND(GDP_Growth_Pct, 1)            AS GDP_Growth_Pct
FROM master
WHERE Category IN ('Focus', 'Southern Rival')
  AND Year >= 1970
ORDER BY Year, GDP_Growth_Pct DESC;


-- ──────────────────────────────────────────────────────────
-- QUERY 05: Housing Affordability Comparison (2020)
-- Lower ratio = more affordable
-- ──────────────────────────────────────────────────────────
SELECT
    City,
    Category,
    Median_Home_Value_Thousands,
    COLI_Index,
    GDP_Per_Capita_2020USD,
    Affordability_Ratio,
    RANK() OVER (ORDER BY Affordability_Ratio ASC) AS Affordability_Rank
FROM master
WHERE Year = 2020
ORDER BY Affordability_Ratio ASC;


-- ──────────────────────────────────────────────────────────
-- QUERY 06: Atlanta's Biggest Growth Decades
-- Ranked by population growth %
-- ──────────────────────────────────────────────────────────
SELECT
    Year,
    Population_Thousands,
    ROUND(Pop_Growth_Pct, 1)            AS Pop_Growth_Pct,
    GDP_Billions_2020USD,
    ROUND(GDP_Growth_Pct, 1)            AS GDP_Growth_Pct
FROM master
WHERE City = 'Atlanta'
  AND Pop_Growth_Pct IS NOT NULL
ORDER BY Pop_Growth_Pct DESC;


-- ──────────────────────────────────────────────────────────
-- QUERY 07: Cost of Living Over Time — Southern Cities
-- How has Atlanta's affordability edge changed?
-- ──────────────────────────────────────────────────────────
SELECT
    m.Year,
    m.City,
    m.COLI_Index
FROM master m
WHERE m.Category IN ('Focus', 'Southern Rival')
  AND m.COLI_Index IS NOT NULL
ORDER BY m.Year, m.COLI_Index ASC;


-- ──────────────────────────────────────────────────────────
-- QUERY 08: Key Events joined with Atlanta's metrics
-- What was happening economically when each event occurred?
-- ──────────────────────────────────────────────────────────
SELECT
    e.Year,
    e.Event,
    e.Category                          AS Event_Type,
    e.Impact,
    m.Population_Thousands,
    m.GDP_Billions_2020USD,
    m.Median_Home_Value_Thousands
FROM key_events e
LEFT JOIN master m
    ON m.Year = (
        SELECT MAX(Year) FROM master
        WHERE City = 'Atlanta' AND Year <= e.Year
    )
    AND m.City = 'Atlanta'
ORDER BY e.Year;


-- ──────────────────────────────────────────────────────────
-- QUERY 09: New Orleans vs Atlanta — The Divergence Story
-- Two Southern cities that went very different directions
-- ──────────────────────────────────────────────────────────
SELECT
    Year,
    City,
    Population_Thousands,
    ROUND(Pop_Growth_Pct, 1)            AS Pop_Growth_Pct,
    GDP_Billions_2020USD
FROM master
WHERE City IN ('Atlanta', 'New Orleans')
ORDER BY Year, City;


-- ──────────────────────────────────────────────────────────
-- QUERY 10: Atlanta's Population Rank Over Time
-- Did Atlanta climb or fall among major US metros?
-- ──────────────────────────────────────────────────────────
SELECT
    Year,
    City,
    Population_Thousands,
    Pop_Rank_By_Decade                  AS Rank_Among_11_Cities
FROM master
WHERE City = 'Atlanta'
ORDER BY Year;
