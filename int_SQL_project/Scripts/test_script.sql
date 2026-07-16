-- title: Sales copy table
WITH sales_copy AS (
	SELECT
		*
	FROM
		sales
	LIMIT 10
) 
-- title: Customer count
SELECT
	*
FROM
	sales_copy;

SELECT 
	COUNT(*)
FROM 
	customer 
