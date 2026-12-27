-- Question 2: Which roles have "Very high" AI exposure and are also expected to decline?
-- Skills: WHERE, AND
--
-- Both labels are published by the US Bureau of Labor Statistics (BLS).
-- BLS warns that exposure does not mean job loss, so read this as two separate facts per role.
-- The list shows the 10 largest matches to keep it short.

SELECT
    role_name,
    workers,
    median_pay,
    growth_pct
FROM role_details
WHERE bls_ai_exposure = 'Very high'
  AND growth_wording = 'Decline'
ORDER BY workers DESC
LIMIT 10;
