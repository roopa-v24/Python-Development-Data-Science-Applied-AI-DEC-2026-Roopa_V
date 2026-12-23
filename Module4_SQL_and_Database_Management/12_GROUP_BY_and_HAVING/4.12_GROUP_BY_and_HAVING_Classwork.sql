-- ==========================================================================
--  Unit 4.12 — GROUP BY and HAVING
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Group rows and aggregate per group
--   • Group by several columns
--   • Filter groups with HAVING
--   • Combine WHERE, GROUP BY, HAVING and ORDER BY
--
--  How to use this file
--   1. Run 00_company_database_postgresql.sql first (it resets the sample data).
--   2. Open this file in pgAdmin's Query Tool (or psql).
--   3. Highlight ONE statement at a time and press F5 / Execute.
--      Compare your output with the '-- Result:' lines below it.
--   4. Statements marked 'Expected error' are meant to fail — read the message.
--   5. In Part B, try each exercise yourself before reading the solution.
--   Note: results were produced on PostgreSQL 16. Version numbers, dates,
--   sizes and ids created during your own experiments may differ slightly.
-- ==========================================================================

-- ==========================================================================
--  PART A — GUIDED EXAMPLES
-- ==========================================================================

-- A1. One row per group
-- ---------------------
-- Every SELECT column must be grouped or aggregated.

SELECT dept_id, COUNT(*) AS staff, SUM(salary) AS payroll, ROUND(AVG(salary)) AS avg_salary FROM employees GROUP BY dept_id ORDER BY payroll DESC;
-- Result:
--    dept_id | staff | payroll | avg_salary
--   ---------+-------+---------+------------
--          1 |     3 |  178000 |      59333
--          3 |     2 |  106000 |      53000
--          2 |     2 |   94000 |      47000
--       NULL |     1 |   40000 |      40000
--   (4 rows)

-- A2. Grouping by several columns
-- -------------------------------
-- One group per combination.

SELECT city, dept_id, COUNT(*) AS staff FROM employees GROUP BY city, dept_id ORDER BY city, dept_id;
-- Result:
--       city    | dept_id | staff
--   ------------+---------+-------
--    Chennai    |       1 |     2
--    Chennai    |       2 |     1
--    Coimbatore |       1 |     1
--    Madurai    |       2 |     1
--    Madurai    |    NULL |     1
--    Salem      |       3 |     2
--   (6 rows)

-- A3. WHERE before grouping
-- -------------------------
-- Only delivered orders are summarised.

SELECT customer_id, COUNT(*) AS orders, SUM(total) AS spent FROM orders WHERE status = 'delivered' GROUP BY customer_id ORDER BY customer_id;
-- Result:
--    customer_id | orders |  spent 
--   -------------+--------+---------
--              1 |      3 | 7240.00
--              2 |      1 |  640.00
--              3 |      1 | 4300.00
--              5 |      1 | 5600.00
--   (4 rows)

-- A4. HAVING filters groups
-- -------------------------
-- Conditions on aggregates belong in HAVING.

SELECT dept_id, ROUND(AVG(salary)) AS avg_salary FROM employees GROUP BY dept_id HAVING AVG(salary) > 50000 ORDER BY dept_id;
-- Result:
--    dept_id | avg_salary
--   ---------+------------
--          1 |      59333
--          3 |      53000
--   (2 rows)

-- A5. Everything together
-- -----------------------
-- FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT

SELECT customer_id, COUNT(*) AS delivered_orders, SUM(total) AS spent
FROM orders
WHERE status = 'delivered'
GROUP BY customer_id
HAVING COUNT(*) >= 2
ORDER BY spent DESC;
-- Result:
--    customer_id | delivered_orders |  spent 
--   -------------+------------------+---------
--              1 |                3 | 7240.00
--   (1 row)

-- A6. Aggregates are not allowed in WHERE
-- ---------------------------------------
-- WHERE runs before the groups exist.

SELECT dept_id, COUNT(*) FROM employees WHERE COUNT(*) > 2 GROUP BY dept_id;
-- Expected error:
--   ERROR:  aggregate functions are not allowed in WHERE

-- A7. Revenue per month
-- ---------------------
-- TO_CHAR formats dates (SQLite: strftime).

SELECT TO_CHAR(order_date, 'YYYY-MM') AS month, COUNT(*) AS orders, SUM(total) AS revenue FROM orders GROUP BY month ORDER BY month;
-- Result:
--     month  | orders | revenue 
--   ---------+--------+----------
--    2026-05 |      1 |  1250.00
--    2026-06 |      9 | 18655.00
--   (2 rows)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Employees per city.
-- Solution:
SELECT city, COUNT(*) AS staff FROM employees GROUP BY city ORDER BY staff DESC, city;
-- Result:
--       city    | staff
--   ------------+-------
--    Chennai    |     3
--    Madurai    |     2
--    Salem      |     2
--    Coimbatore |     1
--   (4 rows)

-- Exercise 2
-- Orders per status.
-- Solution:
SELECT status, COUNT(*) AS orders FROM orders GROUP BY status ORDER BY status;
-- Result:
--      status  | orders
--   -----------+--------
--    cancelled |      1
--    delivered |      6
--    pending   |      1
--    shipped   |      2
--   (4 rows)

-- Exercise 3
-- Units sold per product_id, best first.
-- Solution:
SELECT product_id, SUM(qty) AS units FROM order_items GROUP BY product_id ORDER BY units DESC;
-- Result:
--    product_id | units
--   ------------+-------
--             2 |    53
--             1 |    42
--             3 |    16
--             4 |    10
--   (4 rows)

-- Exercise 4
-- Departments with more than 2 employees.
-- Solution:
SELECT dept_id, COUNT(*) AS staff FROM employees GROUP BY dept_id HAVING COUNT(*) > 2;
-- Result:
--    dept_id | staff
--   ---------+-------
--          1 |     3
--   (1 row)

-- Exercise 5
-- Customers whose total order value exceeds 5,000.
-- Solution:
SELECT customer_id, SUM(total) AS spent FROM orders GROUP BY customer_id HAVING SUM(total) > 5000 ORDER BY spent DESC;
-- Result:
--    customer_id |  spent 
--   -------------+---------
--              1 | 7240.00
--              5 | 5875.00
--              3 | 5020.00
--   (3 rows)

-- Exercise 6
-- Count delivered and other orders per customer in one query with FILTER.
-- Solution:
SELECT customer_id, COUNT(*) FILTER (WHERE status = 'delivered') AS delivered, COUNT(*) FILTER (WHERE status <> 'delivered') AS other FROM orders GROUP BY customer_id ORDER BY customer_id;
-- Result:
--    customer_id | delivered | other
--   -------------+-----------+-------
--              1 |         3 |     0
--              2 |         1 |     1
--              3 |         1 |     1
--              4 |         0 |     1
--              5 |         1 |     1
--   (5 rows)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. Which columns may appear in SELECT with GROUP BY?
-- Answer: Grouped columns and aggregates.
--
-- Q2. WHERE vs HAVING?
-- Answer: WHERE filters rows before grouping; HAVING filters groups after.
--
-- Q3. Can HAVING use aggregates?
-- Answer: Yes.
--
-- Q4. Order of clauses?
-- Answer: FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY, LIMIT.
--
-- Q5. What does GROUP BY do with NULL values?
-- Answer: All NULLs form one group.
--
-- ==========================================================================
--  SUMMARY
--   • GROUP BY makes one row per group.
--   • Aggregates are computed per group.
--   • HAVING filters groups; WHERE filters rows.
--   • Combine with ORDER BY for ranked reports.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
