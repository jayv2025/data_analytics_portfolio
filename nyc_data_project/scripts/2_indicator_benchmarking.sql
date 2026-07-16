-- Compare average INDEX Score
SELECT
    goal_name,
    ROUND(AVG(index_score), 3) AS avg_index_score,
    ROUND(AVG(total_outcome), 3) AS avg_total_outcome
FROM goal_scores
GROUP BY goal_name
ORDER BY avg_index_score ASC;

-- Weakest goal identified
SELECT 
	il.indicator_name,
	ROUND(AVG(il.indicator_outcome_raw::NUMERIC), 4) AS avg_outcome,
	COUNT(*) AS n 
FROM indicators_long il 
JOIN goal_scores g ON g.puma = il.puma AND g.goal = il.goal 
WHERE g.goal_name = 'Goal 1: Financial Services'
	AND il.indicator_outcome_raw  ~'^[0-9.]+$'
GROUP BY il.indicator_name 
ORDER BY n DESC, 
	avg_outcome ASC;