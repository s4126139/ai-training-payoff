-- Question 3: Which job groups have the most workers in roles the BLS rates "Very high" for AI exposure?
-- Skills: JOIN, GROUP BY, SUM, and a first look at CASE
--
-- JOIN connects tables that share a code: role_code links a role to its AI exposure,
-- and group_code links it to its job group. GROUP BY then gives one row per group.
-- BLS hides some small counts. counted_workers adds up the roles with a published count,
-- and the share is of those workers, not of the whole group.
-- BLS warns that exposure does not mean job loss. It also does not show who needs training.

SELECT
    g.group_name,
    g.workers,
    g.mean_pay,
    g.median_pay,
    SUM(w.workers) AS counted_workers,
    SUM(CASE WHEN o.bls_ai_exposure = 'Very high' THEN w.workers ELSE 0 END) AS very_high_workers,
    ROUND(
        100.0 * SUM(CASE WHEN o.bls_ai_exposure = 'Very high' THEN w.workers ELSE 0 END) / SUM(w.workers), 1
    ) AS very_high_share_pct
FROM job_groups AS g
JOIN workforce AS w ON w.group_code = g.group_code
JOIN outlook AS o ON o.role_code = w.role_code
GROUP BY g.group_code
ORDER BY very_high_workers DESC, g.workers DESC;
