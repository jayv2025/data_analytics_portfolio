WITH poverty_health AS (
	SELECT 
		n.puma, 
		n.neighborhood_name,
		n.borough, 
		n.poverty_rate,
		g.index_score,
		n.median_income 
	FROM neighborhoods n 
	JOIN goal_scores g ON n.puma = g.puma 
	WHERE g.goal = 'Overall Index'
		AND n.poverty_rate IS NOT NULL 
		AND g.index_score IS NOT NULL
)
SELECT 
	CORR(poverty_rate, index_score) AS correlation_coefficient,
	CORR(median_income, index_score) AS correlation_coefficient_income,
	COUNT(*) AS n_neighborhoods
FROM poverty_health ;
