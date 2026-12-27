-- Question 5: What are the three largest roles in each job group, and how much of the group do they hold?
-- Skills: WITH, and window functions: RANK() and SUM() OVER (PARTITION BY ...)
--
-- WITH names a first query so the second one can filter on its results.
-- PARTITION BY restarts the ranking for every group. "Three" only keeps the list short.
-- The share is of workers in roles with a published count, because BLS hides some small ones.

WITH ranked AS (
    SELECT
        group_name,
        role_name,
        workers,
        median_pay,
        bls_ai_exposure,
        growth_wording,
        RANK() OVER (PARTITION BY group_name ORDER BY workers DESC) AS place,
        SUM(workers) OVER (PARTITION BY group_name) AS group_workers
    FROM role_details
)
SELECT
    group_name,
    place,
    role_name,
    workers,
    ROUND(100.0 * workers / group_workers, 1) AS share_of_group_pct,
    median_pay,
    bls_ai_exposure,
    growth_wording
FROM ranked
WHERE place <= 3
ORDER BY group_workers DESC, place;
