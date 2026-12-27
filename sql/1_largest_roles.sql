-- Question 1: Which roles employ the most people in US finance and insurance, and what do they earn?
-- Skills: SELECT, ORDER BY, LIMIT
--
-- LIMIT 10 only keeps the list short. It is not a cut-off with a meaning.

SELECT
    role_name,
    workers,
    median_pay
FROM workforce
ORDER BY workers DESC
LIMIT 10;
