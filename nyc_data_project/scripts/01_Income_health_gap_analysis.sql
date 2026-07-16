CREATE OR REPLACE VIEW income_health_gap AS 
SELECT 
	n.puma, 
	n.neighborhood_name,
	n.borough, 
	n.median_income,
	g.index_score,
	g.score_rank,
	RANK () OVER (ORDER BY n.median_income DESC) AS income_rank,
	RANK () OVER (ORDER BY g.index_score DESC) AS health_rank, 
	RANK () OVER (ORDER BY n.median_income DESC) - RANK () OVER (ORDER BY g.index_score DESC) AS rank_gap
FROM neighborhoods n 
JOIN goal_scores g ON n.puma = g.puma 
WHERE g.goal = 'Overall Index'
	AND n.median_income IS NOT NULL
	AND g.index_score IS NOT NULL;

-- Higher income rank number = lower income; higher health rank number = worse health.
-- A large NEGATIVE rank_gap = high income (low income_rank) but poor health (high health_rank).
SELECT * 
FROM income_health_gap 
ORDER BY rank_gap ASC
LIMIT 10;

SELECT *
FROM income_health_gap
ORDER BY rank_gap DESC 
LIMIT 10;

-- finding drivers for the specific gap 
SELECT 
	n.neighborhood_name,
	il.indicator_name, 
	il.indicator_outcome_raw,
	il.indicator_rank, 
	il.indicator_definition
FROM indicators_long il 
JOIN neighborhoods n ON n.puma = il.puma 
WHERE n.puma IN ('4006','3702','4010','4105','4011','4109','4002','4009','4001','3802')
ORDER BY 
	n.neighborhood_name,
	il.indicator_rank DESC;