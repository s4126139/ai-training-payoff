-- Setup: join the tables into one view, with one row per role.
-- A view is a saved query. The other SQL files read from it like a table.
--
-- growth_wording uses the phrases and cut-offs of the US Bureau of Labor Statistics
-- handbook (docs/evidence.md, item D4). They are not our own.

CREATE VIEW role_details AS
SELECT
    w.role_code,
    w.role_name,
    g.group_name,
    w.workers,
    w.median_pay,
    o.bls_ai_exposure,
    o.growth_pct,
    CASE
        WHEN o.growth_rounded >= 7 THEN 'Much faster than average'
        WHEN o.growth_rounded >= 5 THEN 'Faster than average'
        WHEN o.growth_rounded >= 3 THEN 'As fast as average'
        WHEN o.growth_rounded >= 1 THEN 'Slower than average'
        WHEN o.growth_rounded = 0 THEN 'Little or no change'
        ELSE 'Decline'
    END AS growth_wording
FROM workforce AS w
JOIN job_groups AS g ON g.group_code = w.group_code
JOIN outlook AS o ON o.role_code = w.role_code;
