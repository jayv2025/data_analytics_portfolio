-- COALESCE: Return the first non-null value from a list of expressions. 
-- Syntax: SELECT COALESCE (expression1, expression2,..., default_value);
-- Used to replace NULL values with a default. Common in reporting & data cleaning.

SELECT 
	job_title,
	COALESCE(is_real_job, 'no') AS is_real_job,
	-- COALESCE(salary, job_title) AS salary, need to be same data time
	COALESCE(salary::TEXT, job_title, 'default_value') AS salary
FROM data_jobs jobs;

-- NULLIF: Returns NULL if two expressions are equal; otherwise, returns the first expression.
-- Syntax: SELECT NULLIF(expression1, expression2);
-- Helps prevent division by zero by returning NULL instead of causing an error.
SELECT 
	job_title,
	--NULLIF(is_real_job, 'kinda') AS is_real_job,
	NULLIF(is_real_job, salary::TEXT) AS is_real_job,
	salary
FROM data_jobs;