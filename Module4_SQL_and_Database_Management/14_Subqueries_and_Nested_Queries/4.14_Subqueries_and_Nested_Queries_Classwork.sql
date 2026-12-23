-- ==========================================================================
--  Unit 4.14 — Subqueries and Nested Queries
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Use scalar subqueries in WHERE and SELECT
--   • Use IN, NOT IN, EXISTS and NOT EXISTS
--   • Write correlated subqueries and derived tables
--   • Simplify nested logic with WITH (CTEs)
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

-- A1. Scalar subquery in WHERE
-- ----------------------------
-- Run the inner query alone first, then wrap it.

SELECT AVG(salary) FROM employees;
-- Result:
--           avg        
--   --------------------
--    52250.000000000000
--   (1 row)

SELECT name, salary FROM employees WHERE salary > (SELECT AVG(salary) FROM employees) ORDER BY salary DESC;
-- Result:
--      name  | salary
--   ---------+--------
--    Asha    |  72000
--    Karthik |  70000
--    Divya   |  61000
--   (3 rows)

-- A2. Scalar subquery in SELECT
-- -----------------------------
-- Each salary next to the company average.

SELECT name, salary, (SELECT ROUND(AVG(salary)) FROM employees) AS avg_pay FROM employees ORDER BY emp_id;
-- Result:
--      name  | salary | avg_pay
--   ---------+--------+---------
--    Asha    |  72000 |   52250
--    Ravi    |  48000 |   52250
--    Divya   |  61000 |   52250
--    Kavin   |  36000 |   52250
--    Meena   |  40000 |   52250
--    Arun    |  45000 |   52250
--    Priya   |  46000 |   52250
--    Karthik |  70000 |   52250
--   (8 rows)

-- A3. IN with a subquery
-- ----------------------
-- Customers who have placed at least one order.

SELECT name FROM customers WHERE customer_id IN (SELECT customer_id FROM orders) ORDER BY name;
-- Result:
--          name      
--   ------------------
--    Asha Traders    
--    Divya Mart      
--    Kumar & Sons    
--    Lakshmi Textiles
--    Ravi Stores     
--   (5 rows)

-- A4. EXISTS and NOT EXISTS
-- -------------------------
-- Is there at least one matching row?

SELECT d.name FROM departments d WHERE EXISTS (SELECT 1 FROM employees e WHERE e.dept_id = d.dept_id) ORDER BY d.dept_id;
-- Result:
--     name
--   -------
--    Sales
--    IT   
--    HR   
--   (3 rows)

SELECT c.name FROM customers c WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id);
-- Result:
--         name    
--   ---------------
--    New Age Books
--   (1 row)

-- A5. The NOT IN + NULL trap
-- --------------------------
-- Meena's NULL dept_id makes NOT IN return no rows at all.

SELECT name FROM departments WHERE dept_id NOT IN (SELECT dept_id FROM employees);
-- Result:
--    name
--   ------
--   (0 rows)

SELECT name FROM departments WHERE dept_id NOT IN (SELECT dept_id FROM employees WHERE dept_id IS NOT NULL);
-- Result:
--      name  
--   ----------
--    Research
--   (1 row)

-- A6. Correlated subquery
-- -----------------------
-- Above the average of their own department.

SELECT e.name, e.dept_id, e.salary FROM employees e WHERE e.salary > (SELECT AVG(e2.salary) FROM employees e2 WHERE e2.dept_id = e.dept_id) ORDER BY e.dept_id;
-- Result:
--      name  | dept_id | salary
--   ---------+---------+--------
--    Asha    |       1 |  72000
--    Divya   |       1 |  61000
--    Ravi    |       2 |  48000
--    Karthik |       3 |  70000
--   (4 rows)

-- A7. Derived table and CTE
-- -------------------------
-- The same report two ways.

SELECT dept_id, payroll FROM (SELECT dept_id, SUM(salary) AS payroll FROM employees GROUP BY dept_id) AS t WHERE payroll > 90000 ORDER BY payroll DESC;
-- Result:
--    dept_id | payroll
--   ---------+---------
--          1 |  178000
--          3 |  106000
--          2 |   94000
--   (3 rows)

WITH dept_totals AS (
    SELECT dept_id, SUM(salary) AS payroll FROM employees GROUP BY dept_id
)
SELECT d.name, t.payroll
FROM dept_totals t JOIN departments d ON d.dept_id = t.dept_id
WHERE t.payroll > 90000
ORDER BY t.payroll DESC;
-- Result:
--     name | payroll
--   -------+---------
--    Sales |  178000
--    HR    |  106000
--    IT    |   94000
--   (3 rows)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Employee(s) with the lowest salary.
-- Solution:
SELECT name, salary FROM employees WHERE salary = (SELECT MIN(salary) FROM employees);
-- Result:
--     name | salary
--   -------+--------
--    Kavin |  36000
--   (1 row)

-- Exercise 2
-- Products that have been ordered, using IN.
-- Solution:
SELECT name FROM products WHERE product_id IN (SELECT product_id FROM order_items) ORDER BY name;
-- Result:
--       name   
--   ------------
--    Blue pen  
--    Calculator
--    Notebook  
--    School bag
--   (4 rows)

-- Exercise 3
-- Products never ordered, using NOT EXISTS.
-- Solution:
SELECT p.name FROM products p WHERE NOT EXISTS (SELECT 1 FROM order_items i WHERE i.product_id = p.product_id);
-- Result:
--       name  
--   -----------
--    Desk lamp
--   (1 row)

-- Exercise 4
-- Orders larger than the average delivered order.
-- Solution:
SELECT order_id, total FROM orders WHERE total > (SELECT AVG(total) FROM orders WHERE status = 'delivered') ORDER BY total DESC;
-- Result:
--    order_id |  total 
--   ----------+---------
--         107 | 5600.00
--         109 | 4300.00
--         103 | 3890.00
--   (3 rows)

-- Exercise 5
-- With a CTE: customers whose spending is above the average customer
-- spending.
-- Solution:
WITH spend AS (SELECT customer_id, SUM(total) AS spent FROM orders GROUP BY customer_id)
SELECT c.name, s.spent FROM spend s JOIN customers c ON c.customer_id = s.customer_id
WHERE s.spent > (SELECT AVG(spent) FROM spend)
ORDER BY s.spent DESC;
-- Result:
--          name       |  spent 
--   ------------------+---------
--    Asha Traders     | 7240.00
--    Lakshmi Textiles | 5875.00
--    Divya Mart       | 5020.00
--   (3 rows)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. What is a scalar subquery?
-- Answer: A subquery that returns exactly one value.
--
-- Q2. When does a correlated subquery run?
-- Answer: Once for each row of the outer query.
--
-- Q3. Why prefer NOT EXISTS over NOT IN?
-- Answer: NOT IN returns no rows if the subquery contains a NULL.
--
-- Q4. What must a subquery in FROM have?
-- Answer: An alias.
--
-- Q5. What does WITH create?
-- Answer: A named temporary result (CTE) usable in the main query.
--
-- ==========================================================================
--  SUMMARY
--   • Subqueries are SELECTs inside brackets.
--   • Scalar → one value; IN → list; EXISTS → any rows?
--   • Correlated subqueries refer to the outer row.
--   • CTEs (WITH) make nested logic readable.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
