-- ==========================================================================
--  Unit 4.1 — Introduction to Databases and DBMS
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Explain data, database and DBMS
--   • Compare file storage with a database
--   • Identify tables, rows, columns and keys
--   • Run your first SQL queries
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

-- A1. Which tables are in the database?
-- -------------------------------------
-- PostgreSQL lists its tables in information_schema.tables. (psql shortcut:
-- \dt)

SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' ORDER BY table_name;
-- Result:
--     table_name
--   -------------
--    accounts   
--    customers  
--    departments
--    employees  
--    order_items
--    orders     
--    products   
--   (7 rows)

-- A2. Rows and columns
-- --------------------
-- Each row is one employee (a record); each column is one property (a
-- field).

SELECT * FROM employees;
-- Result:
--    emp_id |   name  | dept_id | salary |    city    | hire_date  | manager_id
--   --------+---------+---------+--------+------------+------------+------------
--         1 | Asha    |       1 |  72000 | Chennai    | 2019-04-01 |       NULL
--         2 | Ravi    |       2 |  48000 | Madurai    | 2021-07-15 |          1
--         3 | Divya   |       1 |  61000 | Chennai    | 2020-01-10 |          1
--         4 | Kavin   |       3 |  36000 | Salem      | 2023-03-01 |          1
--         5 | Meena   |    NULL |  40000 | Madurai    | 2022-11-20 |          1
--         6 | Arun    |       1 |  45000 | Coimbatore | 2024-02-05 |          3
--         7 | Priya   |       2 |  46000 | Chennai    | 2022-06-30 |          2
--         8 | Karthik |       3 |  70000 | Salem      | 2018-09-12 |          1
--   (8 rows)

-- A3. Your first question in SQL
-- ------------------------------
-- Show the name and city of employees who live in Chennai.

SELECT name, city FROM employees WHERE city = 'Chennai';
-- Result:
--     name |   city 
--   -------+---------
--    Asha  | Chennai
--    Divya | Chennai
--    Priya | Chennai
--   (3 rows)

-- A4. The DBMS protects the data
-- ------------------------------
-- Salary has a CHECK rule (salary > 0). The DBMS refuses bad data — a
-- spreadsheet would accept it.

INSERT INTO employees (name, salary) VALUES ('Test', -500);
-- Expected error:
--   ERROR:  new row for relation "employees" violates check constraint "employees_salary_check"
--   DETAIL:  Failing row contains (9, Test, null, -500, null, null, null).

-- A5. One fact stored once
-- ------------------------
-- Department names are stored once in departments; employees only store the
-- dept_id. A JOIN brings them together.

SELECT * FROM departments;
-- Result:
--    dept_id |   name   | building
--   ---------+----------+----------
--          1 | Sales    | A       
--          2 | IT       | B       
--          3 | HR       | A       
--          4 | Research | C       
--   (4 rows)

SELECT e.name, d.name AS department FROM employees e JOIN departments d ON e.dept_id = d.dept_id;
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

-- A6. Instant summaries
-- ---------------------
-- The DBMS answers questions about the whole table immediately.

SELECT COUNT(*) AS employees, MAX(salary) AS highest_salary FROM employees;
-- Result:
--    employees | highest_salary
--   -----------+----------------
--            8 |          72000
--   (1 row)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Show every row of the customers table.
-- Solution:
SELECT * FROM customers;
-- Result:
--    customer_id |       name       |    city    |      email      |   phone   
--   -------------+------------------+------------+-----------------+------------
--              1 | Asha Traders     | Chennai    | asha@traders.in | 9876543210
--              2 | Ravi Stores      | Madurai    | ravi@stores.in  | NULL      
--              3 | Divya Mart       | Coimbatore | divya@mart.in   | 9123456780
--              4 | Kumar & Sons     | Salem      | kumar@sons.in   | 9988776655
--              5 | Lakshmi Textiles | Chennai    | lakshmi@tex.in  | NULL      
--              6 | New Age Books    | Trichy     | books@newage.in | 9090909090
--   (6 rows)

-- Exercise 2
-- Show only the name and price of every product.
-- Solution:
SELECT name, price FROM products;
-- Result:
--       name    | price 
--   ------------+--------
--    Blue pen   |  12.00
--    Notebook   |  45.00
--    School bag | 699.00
--    Calculator | 520.00
--    Desk lamp  | 899.00
--   (5 rows)

-- Exercise 3
-- Show the employees who live in Salem.
-- Solution:
SELECT name, city FROM employees WHERE city = 'Salem';
-- Result:
--      name  |  city
--   ---------+-------
--    Kavin   | Salem
--    Karthik | Salem
--   (2 rows)

-- Exercise 4
-- How many orders are in the database?
-- Solution:
SELECT COUNT(*) AS total_orders FROM orders;
-- Result:
--    total_orders
--   --------------
--              10
--   (1 row)

-- Exercise 5
-- List the columns and data types of the orders table.
-- Solution:
SELECT column_name, data_type FROM information_schema.columns WHERE table_name = 'orders' ORDER BY ordinal_position;
-- Result:
--    column_name |     data_type    
--   -------------+-------------------
--    order_id    | integer          
--    customer_id | integer          
--    emp_id      | integer          
--    order_date  | date             
--    total       | numeric          
--    status      | character varying
--   (6 rows)

-- Exercise 6
-- Which column is the primary key of products?
-- Solution:
SELECT kcu.column_name FROM information_schema.table_constraints tc JOIN information_schema.key_column_usage kcu ON kcu.constraint_name = tc.constraint_name WHERE tc.table_name = 'products' AND tc.constraint_type = 'PRIMARY KEY';
-- Result:
--    column_name
--   -------------
--    product_id 
--   (1 row)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. What is a DBMS?
-- Answer: Software that stores, manages, protects and retrieves data in a
-- database.
--
-- Q2. Name two problems with storing data in many spreadsheets.
-- Answer: Duplicate copies that drift apart, conflicts when many people
-- edit, weak security, no recovery.
--
-- Q3. What is a row also called?
-- Answer: A record.
--
-- Q4. What is a primary key?
-- Answer: A column (or columns) whose value uniquely identifies each row.
--
-- Q5. Which language do we use to talk to relational databases?
-- Answer: SQL (Structured Query Language).
--
-- ==========================================================================
--  SUMMARY
--   • A database is an organised collection of related data.
--   • A DBMS stores, protects and retrieves it.
--   • Tables have rows (records) and columns (fields).
--   • SQL is used to ask questions and change data.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
