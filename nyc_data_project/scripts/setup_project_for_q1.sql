-- Create neighborhood table
CREATE TABLE neighborhoods (
	puma TEXT PRIMARY KEY,
	borough TEXT,
	neighborhood_name TEXT,
	community_district TEXT,
	year_published INT, 
	poverty_rate NUMERIC, 
	median_income NUMERIC,
	perc_white NUMERIC,
	perc_black NUMERIC, 
	perc_asian NUMERIC,
	perc_other NUMERIC, 
	perc_hispanic NUMERIC	
);

INSERT INTO neighborhoods
SELECT DISTINCT
    "PUMA"::TEXT,
    trim("Borough"),
    trim("Neighborhoods"),
    trim("CD"),
    "Year Published",
    "NYC_Poverty_Rate"::NUMERIC,
    NULLIF(REPLACE("Median_Income", ',', ''), '')::NUMERIC,
    "Perc_White"::NUMERIC,
    "Perc_Black"::NUMERIC,
    "Perc_Asian"::NUMERIC,
    "Perc_Other"::NUMERIC,
    "Perc_Hispanic"::NUMERIC
FROM nfh_raw;

-- Create goal_score table 

CREATE TABLE goal_scores (
	puma TEXT REFERENCES neighborhoods(puma),
	goal TEXT,
	goal_name TEXT,
	goal_full_name TEXT, 
	total_outcome NUMERIC,
	goal_rank TEXT,
	index_score NUMERIC,
	score_rank TEXT
);

INSERT INTO goal_scores
SELECT 
	"PUMA"::TEXT,
	TRIM("Goal"),
	TRIM("GoalName"),
	TRIM("GoalFullName"), 
	"TotalOutcome",
	TRIM("GoalRank"),
	"IndexScore", 
	TRIM("ScoreRank")
FROM nfh_raw 
WHERE "Goal" <> 'Majority Race/Ethnicity';

-- Create Indicators_long table 

CREATE TABLE indicators_long(
	puma TEXT REFERENCES neighborhoods(puma),
	goal TEXT,
	indicator_name TEXT,
	indicator_outcome_raw TEXT,
	indicator_rank INT, 
	indicator_definition TEXT
);

INSERT INTO indicators_long
SELECT "PUMA"::text, trim("Goal"), trim("Ind1"), "Ind1Outcome"::text, "Ind1Rank", trim("Ind1Definition") FROM nfh_raw WHERE "Ind1" IS NOT NULL AND trim("Ind1") <> ''
UNION ALL
SELECT "PUMA"::text, trim("Goal"), trim("Ind2"), "Ind2Outcome"::text, "Ind2Rank", trim("Ind2Definition") FROM nfh_raw WHERE "Ind2" IS NOT NULL AND trim("Ind2") <> ''
UNION ALL
SELECT "PUMA"::text, trim("Goal"), trim("Ind3"), "Ind3Outcome"::text, "Ind3Rank", trim("Ind3Definition") FROM nfh_raw WHERE "Ind3" IS NOT NULL AND trim("Ind3") <> ''
UNION ALL
SELECT "PUMA"::text, trim("Goal"), trim("Ind4"), "Ind4Outcome"::text, "Ind4Rank", trim("Ind4Definition") FROM nfh_raw WHERE "Ind4" IS NOT NULL AND trim("Ind4") <> ''
UNION ALL
SELECT "PUMA"::text, trim("Goal"), trim("Ind5"), "Ind5Outcome"::text, "Ind5Rank", trim("Ind5Definition") FROM nfh_raw WHERE "Ind5" IS NOT NULL AND trim("Ind5") <> ''
UNION ALL
SELECT "PUMA"::text, trim("Goal"), trim("Ind6"), "Ind6Outcome"::text, "Ind6Rank", trim("Ind6Definition") FROM nfh_raw WHERE "Ind6" IS NOT NULL AND trim("Ind6") <> ''
UNION ALL
SELECT "PUMA"::text, trim("Goal"), trim("Ind7"), "Ind7Outcome"::text, "Ind7Rank", trim("Ind7Definition") FROM nfh_raw WHERE "Ind7" IS NOT NULL AND trim("Ind7") <> ''
UNION ALL
SELECT "PUMA"::text, trim("Goal"), trim("Ind8"), "Ind8Outcome"::text, "Ind8Rank", trim("Ind8Definition") FROM nfh_raw WHERE "Ind8" IS NOT NULL AND trim("Ind8") <> '';
 