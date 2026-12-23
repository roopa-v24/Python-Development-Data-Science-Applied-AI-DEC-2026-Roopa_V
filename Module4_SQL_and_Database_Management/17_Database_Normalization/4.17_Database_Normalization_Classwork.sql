-- ==========================================================================
--  Unit 4.17 — Database Normalization
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Recognise insert, update and delete anomalies
--   • Apply 1NF, 2NF and 3NF
--   • Split an unnormalized table into related tables
--   • Rebuild the original view with joins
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

-- A1. An unnormalized table
-- -------------------------
-- Customer details repeat and several products sit in one cell.

DROP TABLE IF EXISTS sales_raw, n_order_lines, n_orders, n_customers CASCADE;
-- Result:
--   NOTICE:  table "n_customers" does not exist, skipping
--   NOTICE:  table "n_orders" does not exist, skipping
--   NOTICE:  table "n_order_lines" does not exist, skipping
--   NOTICE:  table "sales_raw" does not exist, skipping
--   DROP TABLE

CREATE TABLE sales_raw (order_id INTEGER, customer VARCHAR(30), cust_city VARCHAR(30), products TEXT, order_date DATE);
-- Result:
--   CREATE TABLE

INSERT INTO sales_raw VALUES
 (101,'Asha','Chennai','Pen, Notebook','2026-06-01'), (102,'Ravi','Madurai','Bag','2026-06-02'),
 (103,'Asha','Chennai','Notebook, Bag, Pen','2026-06-05'), (104,'Asha','Chennai','Calculator','2026-06-09');
-- Result:
--   INSERT 0 4

SELECT * FROM sales_raw ORDER BY order_id;
-- Result:
--    order_id | customer | cust_city |      products      | order_date
--   ----------+----------+-----------+--------------------+------------
--         101 | Asha     | Chennai   | Pen, Notebook      | 2026-06-01
--         102 | Ravi     | Madurai   | Bag                | 2026-06-02
--         103 | Asha     | Chennai   | Notebook, Bag, Pen | 2026-06-05
--         104 | Asha     | Chennai   | Calculator         | 2026-06-09
--   (4 rows)

-- A2. Update anomaly
-- ------------------
-- Asha moves to Salem but only one row is updated — the data now
-- contradicts itself.

UPDATE sales_raw SET cust_city = 'Salem' WHERE order_id = 104;
-- Result:
--   UPDATE 1

SELECT DISTINCT customer, cust_city FROM sales_raw WHERE customer = 'Asha' ORDER BY cust_city;
-- Result:
--    customer | cust_city
--   ----------+-----------
--    Asha     | Chennai  
--    Asha     | Salem    
--   (2 rows)

-- A3. 1NF: one value per cell
-- ---------------------------
-- string_to_array + UNNEST split the product list into rows.

SELECT order_id, TRIM(p) AS product FROM sales_raw, UNNEST(string_to_array(products, ',')) AS p ORDER BY order_id, product;
-- Result:
--    order_id |  product  
--   ----------+------------
--         101 | Notebook  
--         101 | Pen       
--         102 | Bag       
--         103 | Bag       
--         103 | Notebook  
--         103 | Pen       
--         104 | Calculator
--   (7 rows)

-- A4. 2NF / 3NF: each fact with its own key
-- -----------------------------------------
-- Customers, orders and order lines become separate tables.

CREATE TABLE n_customers (customer_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY, name VARCHAR(30) UNIQUE, city VARCHAR(30));
-- Result:
--   CREATE TABLE

INSERT INTO n_customers (name, city) VALUES ('Asha', 'Chennai'), ('Ravi', 'Madurai');
-- Result:
--   INSERT 0 2

CREATE TABLE n_orders (order_id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES n_customers, order_date DATE);
-- Result:
--   CREATE TABLE

INSERT INTO n_orders SELECT s.order_id, c.customer_id, s.order_date FROM sales_raw s JOIN n_customers c ON c.name = s.customer;
-- Result:
--   INSERT 0 4

CREATE TABLE n_order_lines (order_id INTEGER REFERENCES n_orders, product VARCHAR(30), PRIMARY KEY (order_id, product));
-- Result:
--   CREATE TABLE

INSERT INTO n_order_lines SELECT order_id, TRIM(p) FROM sales_raw, UNNEST(string_to_array(products, ',')) AS p;
-- Result:
--   INSERT 0 7

SELECT * FROM n_orders ORDER BY order_id;
-- Result:
--    order_id | customer_id | order_date
--   ----------+-------------+------------
--         101 |           1 | 2026-06-01
--         102 |           2 | 2026-06-02
--         103 |           1 | 2026-06-05
--         104 |           1 | 2026-06-09
--   (4 rows)

-- A5. Update in one place, rebuild with a join
-- --------------------------------------------
-- Asha's city is now stored once.

UPDATE n_customers SET city = 'Salem' WHERE name = 'Asha';
-- Result:
--   UPDATE 1

SELECT o.order_id, c.name, c.city, STRING_AGG(l.product, ', ' ORDER BY l.product) AS products, o.order_date
FROM n_orders o
JOIN n_customers c ON c.customer_id = o.customer_id
JOIN n_order_lines l ON l.order_id = o.order_id
GROUP BY o.order_id, c.name, c.city, o.order_date
ORDER BY o.order_id;
-- Result:
--    order_id | name |   city  |      products      | order_date
--   ----------+------+---------+--------------------+------------
--         101 | Asha | Salem   | Notebook, Pen      | 2026-06-01
--         102 | Ravi | Madurai | Bag                | 2026-06-02
--         103 | Asha | Salem   | Bag, Notebook, Pen | 2026-06-05
--         104 | Asha | Salem   | Calculator         | 2026-06-09
--   (4 rows)

-- A6. Delete anomaly
-- ------------------
-- In the raw table, deleting Ravi's only order also loses where Ravi lives.

DELETE FROM sales_raw WHERE customer = 'Ravi';
-- Result:
--   DELETE 1

SELECT DISTINCT customer, cust_city FROM sales_raw;
-- Result:
--    customer | cust_city
--   ----------+-----------
--    Asha     | Chennai  
--    Asha     | Salem    
--   (2 rows)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Split a comma-separated phones column into one row per phone (1NF).
-- Solution:
DROP TABLE IF EXISTS contacts_raw;
-- Result:
--   NOTICE:  table "contacts_raw" does not exist, skipping
--   DROP TABLE
CREATE TABLE contacts_raw (name VARCHAR(20), phones TEXT);
-- Result:
--   CREATE TABLE
INSERT INTO contacts_raw VALUES ('Asha', '98400 11111, 98400 22222'), ('Ravi', '97900 33333');
-- Result:
--   INSERT 0 2
SELECT name, TRIM(ph) AS phone FROM contacts_raw, UNNEST(string_to_array(phones, ',')) AS ph ORDER BY name;
-- Result:
--    name |    phone   
--   ------+-------------
--    Asha | 98400 11111
--    Asha | 98400 22222
--    Ravi | 97900 33333
--   (3 rows)

-- Exercise 2
-- Show that the company database is in 3NF: department names are looked up,
-- not stored in employees.
-- Solution:
SELECT e.name, e.dept_id, d.name AS department FROM employees e LEFT JOIN departments d ON d.dept_id = e.dept_id ORDER BY e.emp_id LIMIT 4;
-- Result:
--     name | dept_id | department
--   -------+---------+------------
--    Asha  |       1 | Sales     
--    Ravi  |       2 | IT        
--    Divya |       1 | Sales     
--    Kavin |       3 | HR        
--   (4 rows)

-- Exercise 3
-- Find duplicated facts: customers whose city appears differently in
-- sales_raw.
-- Solution:
SELECT customer, COUNT(DISTINCT cust_city) AS versions FROM sales_raw GROUP BY customer HAVING COUNT(DISTINCT cust_city) > 1;
-- Result:
--    customer | versions
--   ----------+----------
--    Asha     |        2
--   (1 row)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. Goal of normalization?
-- Answer: Store each fact once to avoid duplication and anomalies.
--
-- Q2. 1NF rule?
-- Answer: Atomic values — one value per cell, no repeating groups.
--
-- Q3. 2NF rule?
-- Answer: 1NF + no non-key column depends on only part of a composite key.
--
-- Q4. 3NF rule?
-- Answer: 2NF + no non-key column depends on another non-key column.
--
-- Q5. Name the three anomalies.
-- Answer: Insert, update and delete anomalies.
--
-- ==========================================================================
--  SUMMARY
--   • Duplication causes insert, update and delete anomalies.
--   • 1NF: atomic values; 2NF: whole key; 3NF: only the key.
--   • Normalized tables are linked by keys.
--   • Joins rebuild combined views when needed.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
