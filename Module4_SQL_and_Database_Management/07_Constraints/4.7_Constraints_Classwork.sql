-- ==========================================================================
--  Unit 4.7 — Constraints – PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Apply PRIMARY KEY, NOT NULL, UNIQUE, CHECK and DEFAULT
--   • Link tables with FOREIGN KEY
--   • Use ON DELETE actions
--   • Read and handle constraint-violation errors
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

-- A1. Constraints already protecting the sample database
-- ------------------------------------------------------
-- Each statement breaks one rule — the database refuses it.

INSERT INTO customers (name) VALUES (NULL);
-- Expected error:
--   ERROR:  null value in column "name" of relation "customers" violates not-null constraint
--   DETAIL:  Failing row contains (7, null, null, null, null).

INSERT INTO customers (name, email) VALUES ('X', 'asha@traders.in');
-- Expected error:
--   ERROR:  duplicate key value violates unique constraint "customers_email_key"
--   DETAIL:  Key (email)=(asha@traders.in) already exists.

INSERT INTO products (sku, name, price) VALUES ('Z-1', 'Bad', -5);
-- Expected error:
--   ERROR:  new row for relation "products" violates check constraint "products_price_check"
--   DETAIL:  Failing row contains (6, Z-1, Bad, null, -5.00).

INSERT INTO departments (dept_id, name) VALUES (1, 'Duplicate');
-- Expected error:
--   ERROR:  duplicate key value violates unique constraint "departments_pkey"
--   DETAIL:  Key (dept_id)=(1) already exists.

INSERT INTO orders (customer_id, order_date, total) VALUES (99, '2026-06-30', 100);
-- Expected error:
--   ERROR:  insert or update on table "orders" violates foreign key constraint "orders_customer_id_fkey"
--   DETAIL:  Key (customer_id)=(99) is not present in table "customers".

-- A2. Defining constraints
-- ------------------------
-- PRIMARY KEY, UNIQUE, NOT NULL, CHECK and DEFAULT on one table.

DROP TABLE IF EXISTS enrollments, courses, students CASCADE;
-- Result:
--   NOTICE:  table "students" does not exist, skipping
--   NOTICE:  table "courses" does not exist, skipping
--   NOTICE:  table "enrollments" does not exist, skipping
--   DROP TABLE

CREATE TABLE students (
    student_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    roll_no    VARCHAR(10) UNIQUE NOT NULL,
    name       VARCHAR(50) NOT NULL,
    age        INTEGER CHECK (age >= 16),
    status     VARCHAR(10) DEFAULT 'active'
);
-- Result:
--   CREATE TABLE

INSERT INTO students (roll_no, name, age) VALUES ('R001', 'Asha', 19) RETURNING *;
-- Result:
--    student_id | roll_no | name | age | status
--   ------------+---------+------+-----+--------
--             1 | R001    | Asha |  19 | active
--   (1 row)

INSERT INTO students (roll_no, name, age) VALUES ('R002', 'Ravi', 14);
-- Expected error:
--   ERROR:  new row for relation "students" violates check constraint "students_age_check"
--   DETAIL:  Failing row contains (2, R002, Ravi, 14, active).

-- A3. ON DELETE CASCADE
-- ---------------------
-- order_items uses ON DELETE CASCADE, so deleting an order deletes its
-- items too.

SELECT COUNT(*) AS items_for_101 FROM order_items WHERE order_id = 101;
-- Result:
--    items_for_101
--   ---------------
--                2
--   (1 row)

DELETE FROM orders WHERE order_id = 101;
-- Result:
--   DELETE 1

SELECT COUNT(*) AS items_for_101 FROM order_items WHERE order_id = 101;
-- Result:
--    items_for_101
--   ---------------
--                0
--   (1 row)

-- A4. ON DELETE SET NULL
-- ----------------------
-- Deleting a department sets its employees' dept_id to NULL.

DELETE FROM departments WHERE dept_id = 3;
-- Result:
--   DELETE 1

SELECT name, dept_id FROM employees WHERE emp_id IN (4, 8);
-- Result:
--      name  | dept_id
--   ---------+---------
--    Kavin   | NULL   
--    Karthik | NULL   
--   (2 rows)

-- A5. RESTRICT (the default)
-- --------------------------
-- orders.customer_id has no ON DELETE action, so a customer with orders
-- cannot be deleted.

DELETE FROM customers WHERE customer_id = 2;
-- Expected error:
--   ERROR:  update or delete on table "customers" violates foreign key constraint "orders_customer_id_fkey" on table "orders"
--   DETAIL:  Key (customer_id)=(2) is still referenced from table "orders".

-- A6. Composite primary key
-- -------------------------
-- (order_id, product_id) together must be unique.

INSERT INTO order_items VALUES (102, 2, 1);
-- Expected error:
--   ERROR:  duplicate key value violates unique constraint "order_items_pkey"
--   DETAIL:  Key (order_id, product_id)=(102, 2) already exists.

-- A7. Adding and listing constraints
-- ----------------------------------
-- Named constraints give clearer error messages.

ALTER TABLE students ADD CONSTRAINT students_status_check CHECK (status IN ('active', 'inactive'));
-- Result:
--   ALTER TABLE

SELECT constraint_name, constraint_type FROM information_schema.table_constraints WHERE table_name = 'students' AND constraint_type <> 'CHECK' OR constraint_name = 'students_status_check' ORDER BY 1;
-- Result:
--       constraint_name    | constraint_type
--   -----------------------+-----------------
--    students_pkey         | PRIMARY KEY    
--    students_roll_no_key  | UNIQUE         
--    students_status_check | CHECK          
--   (3 rows)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Create courses (code PK, title NOT NULL) and enrollments (student_id FK
-- with CASCADE, course_code FK, marks CHECK 0–100, composite PK).
-- Solution:
CREATE TABLE courses (code VARCHAR(10) PRIMARY KEY, title VARCHAR(60) NOT NULL);
-- Result:
--   CREATE TABLE
CREATE TABLE enrollments (
    student_id  INTEGER REFERENCES students(student_id) ON DELETE CASCADE,
    course_code VARCHAR(10) REFERENCES courses(code),
    marks       INTEGER CHECK (marks BETWEEN 0 AND 100),
    PRIMARY KEY (student_id, course_code)
);
-- Result:
--   CREATE TABLE

-- Exercise 2
-- Insert a course and a valid enrollment, then try an enrollment for a
-- missing course.
-- Solution:
INSERT INTO courses VALUES ('PY101', 'Python Basics');
-- Result:
--   INSERT 0 1
INSERT INTO enrollments VALUES (1, 'PY101', 88);
-- Result:
--   INSERT 0 1
INSERT INTO enrollments VALUES (1, 'XX999', 70);
-- Expected error:
--   ERROR:  insert or update on table "enrollments" violates foreign key constraint "enrollments_course_code_fkey"
--   DETAIL:  Key (course_code)=(XX999) is not present in table "courses".

-- Exercise 3
-- Try to insert marks of 120.
-- Solution:
INSERT INTO enrollments VALUES (1, 'PY101', 120);
-- Expected error:
--   ERROR:  new row for relation "enrollments" violates check constraint "enrollments_marks_check"
--   DETAIL:  Failing row contains (1, PY101, 120).

-- Exercise 4
-- Delete student 1 and show that the enrollments were removed by CASCADE.
-- Solution:
DELETE FROM students WHERE student_id = 1;
-- Result:
--   DELETE 1
SELECT COUNT(*) AS enrollments_left FROM enrollments;
-- Result:
--    enrollments_left
--   ------------------
--                   0
--   (1 row)

-- Exercise 5
-- Make employees.city required for new rows: add a NOT NULL constraint (all
-- current rows have a city).
-- Solution:
ALTER TABLE employees ALTER COLUMN city SET NOT NULL;
-- Result:
--   ALTER TABLE
INSERT INTO employees (name, salary) VALUES ('NoCity', 30000);
-- Expected error:
--   ERROR:  null value in column "city" of relation "employees" violates not-null constraint
--   DETAIL:  Failing row contains (9, NoCity, null, 30000, null, null, null).

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. Difference between PRIMARY KEY and UNIQUE?
-- Answer: Both prevent duplicates; a primary key also forbids NULL and
-- there is only one per table.
--
-- Q2. What does ON DELETE CASCADE do?
-- Answer: Deletes child rows when their parent row is deleted.
--
-- Q3. What happens with ON DELETE SET NULL?
-- Answer: Child foreign keys become NULL.
--
-- Q4. What must you do in SQLite to enforce foreign keys?
-- Answer: Run PRAGMA foreign_keys = ON;
--
-- Q5. Which constraint keeps marks between 0 and 100?
-- Answer: CHECK (marks BETWEEN 0 AND 100).
--
-- ==========================================================================
--  SUMMARY
--   • Constraints make the database reject invalid data.
--   • PRIMARY KEY, UNIQUE, NOT NULL, CHECK and DEFAULT protect columns.
--   • FOREIGN KEY links tables; ON DELETE controls deletions.
--   • Name constraints and list them via information_schema.table_constraints.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
