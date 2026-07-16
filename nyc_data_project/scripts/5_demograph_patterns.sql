WITH demo_health AS (
	SELECT 
		n.puma,
		n.perc_white,
		n.perc_black,
		n.perc_asian,
		n.per_hispanic,
		n.perc_other,
		n.median_income, 
		g.index_score
	FROM neighborhoods n 
	JOIN goal_scores g ON n.puma = g.puma
	WHERE g.goal = 'Overall Index'
),demo_income AS (
 SELECT 
 	perc_white, 
 	perc_black,
 	perc_asian, 
 	per_hispanic, 
 	perc_other, 
 	median_income
 FROM neighborhoods 
)
SELECT 
	ROUND(CORR(perc_white, index_score)::NUMERIC, 3) AS corr_white,
	ROUND(CORR(perc_black, index_score)::NUMERIC, 3) AS corr_black,
	ROUND(CORR(perc_asian, index_score)::NUMERIC, 3) AS corr_asian,
	ROUND(CORR(per_hispanic, index_score)::NUMERIC, 3) AS corr_hispanic,
	ROUND(CORR(perc_other, index_score)::NUMERIC, 3) AS corr_other,
	COUNT (*) AS n_neighborhoods,
	ROUND(CORR(perc_white, median_income)::NUMERIC, 3) AS corr_white_income,
	ROUND(CORR(perc_black, median_income)::NUMERIC, 3) AS corr_black_income,
	ROUND(CORR(perc_asian, median_income)::NUMERIC, 3) AS corr_asian_income,
	ROUND(CORR(per_hispanic, median_income)::NUMERIC, 3) AS corr_hispanic_income,
	ROUND(CORR(perc_other, median_income)::NUMERIC, 3) AS corr_other_income
FROM demo_health;
