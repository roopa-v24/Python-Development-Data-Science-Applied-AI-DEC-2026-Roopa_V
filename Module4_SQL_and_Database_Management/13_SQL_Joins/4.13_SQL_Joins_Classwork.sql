-- ==========================================================================
--  Unit 4.13 — SQL Joins – INNER, LEFT, RIGHT and FULL
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Combine tables with INNER JOIN
--   • Keep unmatched rows with LEFT, RIGHT and FULL joins
--   • Join three or more tables
--   • Find unmatched rows and write self joins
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

-- A1. INNER JOIN
-- --------------
-- Only matching rows: Meena (no department) and Research (no staff) are
-- left out.

SELECT e.name, d.name AS department FROM employees e INNER JOIN departments d ON e.dept_id = d.dept_id ORDER BY e.emp_id;
-- Result:
--      name  | department
--   ---------+------------
--    Asha    | Sales     
--    Ravi    | IT        
--    Divya   | Sales     
--    Kavin   | HR        
--    Arun    | Sales     
--    Priya   | IT        
--    Karthik | HR        
--   (7 rows)

-- A2. LEFT JOIN
-- -------------
-- All employees; the department is NULL where there is no match.

SELECT e.name, d.name AS department FROM employees e LEFT JOIN departments d ON e.dept_id = d.dept_id ORDER BY e.emp_id;
-- Result:
--      name  | department
--   ---------+------------
--    Asha    | Sales     
--    Ravi    | IT        
--    Divya   | Sales     
--    Kavin   | HR        
--    Meena   | NULL      
--    Arun    | Sales     
--    Priya   | IT        
--    Karthik | HR        
--   (8 rows)

-- A3. RIGHT JOIN
-- --------------
-- All departments.

SELECT e.name, d.name AS department FROM employees e RIGHT JOIN departments d ON e.dept_id = d.dept_id ORDER BY d.dept_id, e.emp_id;
-- Result:
--      name  | department
--   ---------+------------
--    Asha    | Sales     
--    Divya   | Sales     
--    Arun    | Sales     
--    Ravi    | IT        
--    Priya   | IT        
--    Kavin   | HR        
--    Karthik | HR        
--    NULL    | Research  
--   (8 rows)

-- A4. FULL OUTER JOIN
-- -------------------
-- Everything from both sides.

SELECT COALESCE(e.name, '(no staff)') AS employee, COALESCE(d.name, '(no dept)') AS department FROM employees e FULL OUTER JOIN departments d ON e.dept_id = d.dept_id ORDER BY e.emp_id NULLS LAST;
-- Result:
--     employee  | department
--   ------------+------------
--    Asha       | Sales     
--    Ravi       | IT        
--    Divya      | Sales     
--    Kavin      | HR        
--    Meena      | (no dept) 
--    Arun       | Sales     
--    Priya      | IT        
--    Karthik    | HR        
--    (no staff) | Research  
--   (9 rows)

-- A5. Finding unmatched rows
-- --------------------------
-- LEFT JOIN + IS NULL.

SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id WHERE o.order_id IS NULL;
-- Result:
--         name    
--   ---------------
--    New Age Books
--   (1 row)

SELECT p.name FROM products p LEFT JOIN order_items i ON i.product_id = p.product_id WHERE i.order_id IS NULL;
-- Result:
--       name  
--   -----------
--    Desk lamp
--   (1 row)

-- A6. Three tables
-- ----------------
-- Orders with customer and handling employee.

SELECT o.order_id, c.name AS customer, e.name AS handled_by, o.total
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
JOIN employees e ON e.emp_id = o.emp_id
ORDER BY o.total DESC;
-- Result:
--    order_id |     customer     | handled_by |  total 
--   ----------+------------------+------------+---------
--         107 | Lakshmi Textiles | Arun       | 5600.00
--         109 | Divya Mart       | Divya      | 4300.00
--         103 | Asha Traders     | Arun       | 3890.00
--         106 | Asha Traders     | Priya      | 2100.00
--         101 | Asha Traders     | Asha       | 1250.00
--         108 | Ravi Stores      | Asha       |  980.00
--         104 | Divya Mart       | Asha       |  720.00
--         102 | Ravi Stores      | Divya      |  640.00
--         110 | Lakshmi Textiles | Ravi       |  275.00
--         105 | Kumar & Sons     | Divya      |  150.00
--   (10 rows)

-- A7. Self join
-- -------------
-- Each employee with their manager.

SELECT e.name AS employee, m.name AS manager FROM employees e LEFT JOIN employees m ON e.manager_id = m.emp_id ORDER BY e.emp_id;
-- Result:
--    employee | manager
--   ----------+---------
--    Asha     | NULL   
--    Ravi     | Asha   
--    Divya    | Asha   
--    Kavin    | Asha   
--    Meena    | Asha   
--    Arun     | Divya  
--    Priya    | Ravi   
--    Karthik  | Asha   
--   (8 rows)

-- A8. USING shortcut
-- ------------------
-- When both columns have the same name, USING (col) replaces ON a.col =
-- b.col.

SELECT name, order_id, total FROM customers JOIN orders USING (customer_id) WHERE city = 'Chennai' ORDER BY order_id;
-- Result:
--          name       | order_id |  total 
--   ------------------+----------+---------
--    Asha Traders     |      101 | 1250.00
--    Asha Traders     |      103 | 3890.00
--    Asha Traders     |      106 | 2100.00
--    Lakshmi Textiles |      107 | 5600.00
--    Lakshmi Textiles |      110 |  275.00
--   (5 rows)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Each order with customer name and city.
-- Solution:
SELECT o.order_id, c.name, c.city, o.total FROM orders o JOIN customers c ON c.customer_id = o.customer_id ORDER BY o.order_id;
-- Result:
--    order_id |       name       |    city    |  total 
--   ----------+------------------+------------+---------
--         101 | Asha Traders     | Chennai    | 1250.00
--         102 | Ravi Stores      | Madurai    |  640.00
--         103 | Asha Traders     | Chennai    | 3890.00
--         104 | Divya Mart       | Coimbatore |  720.00
--         105 | Kumar & Sons     | Salem      |  150.00
--         106 | Asha Traders     | Chennai    | 2100.00
--         107 | Lakshmi Textiles | Chennai    | 5600.00
--         108 | Ravi Stores      | Madurai    |  980.00
--         109 | Divya Mart       | Coimbatore | 4300.00
--         110 | Lakshmi Textiles | Chennai    |  275.00
--   (10 rows)

-- Exercise 2
-- Every department with its number of employees (including 0).
-- Solution:
SELECT d.name, COUNT(e.emp_id) AS staff FROM departments d LEFT JOIN employees e ON e.dept_id = d.dept_id GROUP BY d.dept_id, d.name ORDER BY d.dept_id;
-- Result:
--      name   | staff
--   ----------+-------
--    Sales    |     3
--    IT       |     2
--    HR       |     2
--    Research |     0
--   (4 rows)

-- Exercise 3
-- Each order line with product name and line total.
-- Solution:
SELECT i.order_id, p.name, i.qty, i.qty * p.price AS line_total FROM order_items i JOIN products p ON p.product_id = i.product_id ORDER BY i.order_id, p.name;
-- Result:
--    order_id |    name    | qty | line_total
--   ----------+------------+-----+------------
--         101 | Blue pen   |  20 |     240.00
--         101 | Notebook   |  10 |     450.00
--         102 | Notebook   |  14 |     630.00
--         103 | Calculator |   1 |     520.00
--         103 | School bag |   5 |    3495.00
--         104 | Calculator |   1 |     520.00
--         104 | Notebook   |   4 |     180.00
--         105 | Blue pen   |  12 |     144.00
--         106 | School bag |   3 |    2097.00
--         107 | School bag |   8 |    5592.00
--         108 | Blue pen   |   6 |      72.00
--         108 | Notebook   |  20 |     900.00
--         109 | Calculator |   8 |    4160.00
--         110 | Blue pen   |   4 |      48.00
--         110 | Notebook   |   5 |     225.00
--   (15 rows)

-- Exercise 4
-- Total spent per customer including customers with no orders (0).
-- Solution:
SELECT c.name, COALESCE(SUM(o.total), 0) AS spent FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id GROUP BY c.customer_id, c.name ORDER BY spent DESC;
-- Result:
--          name       |  spent 
--   ------------------+---------
--    Asha Traders     | 7240.00
--    Lakshmi Textiles | 5875.00
--    Divya Mart       | 5020.00
--    Ravi Stores      | 1620.00
--    Kumar & Sons     |  150.00
--    New Age Books    |       0
--   (6 rows)

-- Exercise 5
-- Departments with no employees.
-- Solution:
SELECT d.name FROM departments d LEFT JOIN employees e ON e.dept_id = d.dept_id WHERE e.emp_id IS NULL;
-- Result:
--      name  
--   ----------
--    Research
--   (1 row)

-- Exercise 6
-- How many rows does employees × departments produce without ON?
-- Solution:
SELECT COUNT(*) AS pairs FROM employees CROSS JOIN departments;
-- Result:
--    pairs
--   -------
--       32
--   (1 row)
-- Why: 8 × 4 = 32 meaningless pairs — always join with ON.

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. Which join keeps all rows from the left table?
-- Answer: LEFT JOIN.
--
-- Q2. Which join returns only matches?
-- Answer: INNER JOIN.
--
-- Q3. How do you find customers with no orders?
-- Answer: LEFT JOIN orders and keep rows where the order id IS NULL.
--
-- Q4. What is a self join?
-- Answer: Joining a table to itself with two aliases, e.g. employee →
-- manager.
--
-- Q5. What happens without an ON condition?
-- Answer: A Cartesian product: every row paired with every row.
--
-- ==========================================================================
--  SUMMARY
--   • JOIN combines tables on related columns.
--   • INNER: matches; LEFT/RIGHT: one side kept; FULL: both sides.
--   • LEFT JOIN + IS NULL finds unmatched rows.
--   • Chain joins for three or more tables.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
