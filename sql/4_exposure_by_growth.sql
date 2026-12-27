-- Question 4: How many workers are in each mix of AI exposure and expected job growth?
-- Skills: CASE inside SUM, GROUP BY
--
-- Each CASE counts a role's workers only when the role belongs in that column.
-- The rows and columns are the published BLS categories.

SELECT
    bls_ai_exposure,
    COUNT(*) AS roles,
    SUM(workers) AS workers,
    SUM(CASE WHEN growth_wording = 'Much faster than average' THEN workers ELSE 0 END) AS much_faster_than_average,
    SUM(CASE WHEN growth_wording = 'Faster than average' THEN workers ELSE 0 END) AS faster_than_average,
    SUM(CASE WHEN growth_wording = 'As fast as average' THEN workers ELSE 0 END) AS as_fast_as_average,
    SUM(CASE WHEN growth_wording = 'Slower than average' THEN workers ELSE 0 END) AS slower_than_average,
    SUM(CASE WHEN growth_wording = 'Little or no change' THEN workers ELSE 0 END) AS little_or_no_change,
    SUM(CASE WHEN growth_wording = 'Decline' THEN workers ELSE 0 END) AS decline
FROM role_details
GROUP BY bls_ai_exposure
ORDER BY
    CASE bls_ai_exposure WHEN 'Very high' THEN 1 WHEN 'High' THEN 2 WHEN 'Moderate' THEN 3 ELSE 4 END;
