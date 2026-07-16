WITH borough_stats AS (
	SELECT 
		n.borough,
		ROUND(AVG(n.median_income), 0) AS avg_median_income, 
		ROUND(AVG(g.index_score), 0) AS avg_index_score,
		COUNT(*) AS n_neighborhoods
	FROM neighborhoods n 
	JOIN goal_scores g ON n.puma = g.puma 
	WHERE g.goal = 'Overall Index'
	GROUP BY n.borough 
), borough_ranks AS (
	SELECT
		*, 
		RANK() OVER (ORDER BY avg_median_income DESC) AS income_rank,
		RANK() OVER (ORDER BY avg_index_score DESC) AS health_rank
	FROM borough_stats
)

SELECT 
	*,
	income_rank - health_rank AS rank_gap 
FROM borough_ranks 
ORDER BY avg_index_score DESC;