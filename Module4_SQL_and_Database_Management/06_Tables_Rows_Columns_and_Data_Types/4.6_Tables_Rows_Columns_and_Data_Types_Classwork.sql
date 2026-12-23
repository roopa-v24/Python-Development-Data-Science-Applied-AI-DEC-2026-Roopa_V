-- ==========================================================================
--  Unit 4.6 — Tables, Rows, Columns and Data Types
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Create tables with suitable data types
--   • Insert rows and inspect table structure
--   • Alter and drop tables
--   • Choose data types for real-world fields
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

-- A1. Creating a table
-- --------------------
-- Every column has a name, a data type and optional rules.

DROP TABLE IF EXISTS students;
-- Result:
--   NOTICE:  table "students" does not exist, skipping
--   DROP TABLE

CREATE TABLE students (
    id         INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name       VARCHAR(50) NOT NULL,
    city       VARCHAR(30),
    cgpa       NUMERIC(3,1),
    is_active  BOOLEAN DEFAULT true,
    joined_on  DATE DEFAULT CURRENT_DATE
);
-- Result:
--   CREATE TABLE

-- A2. Adding rows
-- ---------------
-- Columns you leave out get their DEFAULT (or NULL).

INSERT INTO students (name, city, cgpa) VALUES ('Asha','Chennai',8.7), ('Ravi','Madurai',7.9), ('Divya','Coimbatore',9.1);
-- Result:
--   INSERT 0 3

SELECT id, name, city, cgpa, is_active FROM students;
-- Result:
--    id |  name |    city    | cgpa | is_active
--   ----+-------+------------+------+-----------
--     1 | Asha  | Chennai    |  8.7 | true     
--     2 | Ravi  | Madurai    |  7.9 | true     
--     3 | Divya | Coimbatore |  9.1 | true     
--   (3 rows)

-- A3. Inspecting the structure
-- ----------------------------
-- psql shortcut: \d students

SELECT column_name, data_type, character_maximum_length AS max_len, is_nullable, column_default FROM information_schema.columns WHERE table_name = 'students' ORDER BY ordinal_position;
-- Result:
--    column_name |     data_type     | max_len | is_nullable | column_default
--   -------------+-------------------+---------+-------------+----------------
--    id          | integer           |    NULL | NO          | NULL          
--    name        | character varying |      50 | NO          | NULL          
--    city        | character varying |      30 | YES         | NULL          
--    cgpa        | numeric           |    NULL | YES         | NULL          
--    is_active   | boolean           |    NULL | YES         | true          
--    joined_on   | date              |    NULL | YES         | CURRENT_DATE  
--   (6 rows)

-- A4. Types are enforced
-- ----------------------
-- Wrong types and over-long text are rejected.

INSERT INTO students (name, cgpa) VALUES ('Kavin', 'nine');
-- Expected error:
--   ERROR:  invalid input syntax for type numeric: "nine"

INSERT INTO students (name, cgpa) VALUES ('Kavin', 105.5);
-- Expected error:
--   ERROR:  numeric field overflow
--   DETAIL:  A field with precision 3, scale 1 must round to an absolute value less than 10^2.

-- A5. Changing a table
-- --------------------
-- ALTER TABLE adds, renames or changes columns without losing rows.

ALTER TABLE students ADD COLUMN email VARCHAR(80);
-- Result:
--   ALTER TABLE

ALTER TABLE students RENAME COLUMN city TO town;
-- Result:
--   ALTER TABLE

ALTER TABLE students ALTER COLUMN name TYPE VARCHAR(80);
-- Result:
--   ALTER TABLE

SELECT column_name, data_type FROM information_schema.columns WHERE table_name = 'students' ORDER BY ordinal_position;
-- Result:
--    column_name |     data_type    
--   -------------+-------------------
--    id          | integer          
--    name        | character varying
--    town        | character varying
--    cgpa        | numeric          
--    is_active   | boolean          
--    joined_on   | date             
--    email       | character varying
--   (7 rows)

-- A6. Money needs NUMERIC
-- -----------------------
-- Floating-point types are approximate; NUMERIC is exact.

SELECT 0.1::float8 + 0.2::float8 AS double_precision, 0.1::numeric + 0.2::numeric AS numeric_exact;
-- Result:
--      double_precision  | numeric_exact
--   ---------------------+---------------
--    0.30000000000000004 |           0.3
--   (1 row)

-- A7. Dropping a table
-- --------------------
-- Removes the table and every row in it.

DROP TABLE IF EXISTS students;
-- Result:
--   DROP TABLE

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Create a books table: id (identity PK), title (required), author, price
-- NUMERIC(8,2), published DATE.
-- Solution:
DROP TABLE IF EXISTS books;
-- Result:
--   NOTICE:  table "books" does not exist, skipping
--   DROP TABLE
CREATE TABLE books (id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY, title VARCHAR(100) NOT NULL, author VARCHAR(60), price NUMERIC(8,2), published DATE);
-- Result:
--   CREATE TABLE

-- Exercise 2
-- Insert three books and show them sorted by price.
-- Solution:
INSERT INTO books (title, author, price, published) VALUES ('Wings of Fire','A. P. J. Abdul Kalam',350,'1999-01-01'), ('Godan','Premchand',199,'1936-01-01'), ('Malgudi Days','R. K. Narayan',250,'1943-01-01');
-- Result:
--   INSERT 0 3
SELECT title, price FROM books ORDER BY price;
-- Result:
--        title     | price 
--   ---------------+--------
--    Godan         | 199.00
--    Malgudi Days  | 250.00
--    Wings of Fire | 350.00
--   (3 rows)

-- Exercise 3
-- Add a column in_stock BOOLEAN DEFAULT true and check the existing rows.
-- Solution:
ALTER TABLE books ADD COLUMN in_stock BOOLEAN DEFAULT true;
-- Result:
--   ALTER TABLE
SELECT title, in_stock FROM books;
-- Result:
--        title     | in_stock
--   ---------------+----------
--    Wings of Fire | true    
--    Godan         | true    
--    Malgudi Days  | true    
--   (3 rows)

-- Exercise 4
-- Create a staff table with good types for: Aadhaar number, salary, joining
-- date, is_permanent.
-- Solution:
DROP TABLE IF EXISTS staff;
-- Result:
--   NOTICE:  table "staff" does not exist, skipping
--   DROP TABLE
CREATE TABLE staff (aadhaar CHAR(12), salary NUMERIC(10,2), joining_date DATE, is_permanent BOOLEAN);
-- Result:
--   CREATE TABLE
SELECT column_name, data_type FROM information_schema.columns WHERE table_name = 'staff' ORDER BY ordinal_position;
-- Result:
--    column_name  | data_type
--   --------------+-----------
--    aadhaar      | character
--    salary       | numeric  
--    joining_date | date     
--    is_permanent | boolean  
--   (4 rows)
-- Why: Aadhaar is an identifier (no maths, keep every digit) so it is text;
-- salary is money so NUMERIC.

-- Exercise 5
-- Rename books to library_books.
-- Solution:
ALTER TABLE books RENAME TO library_books;
-- Result:
--   ALTER TABLE
SELECT COUNT(*) AS books FROM library_books;
-- Result:
--    books
--   -------
--        3
--   (1 row)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. Best type for money?
-- Answer: NUMERIC(p, s) — exact decimals.
--
-- Q2. Why store phone numbers as text?
-- Answer: No maths, and leading zeros must be kept.
--
-- Q3. Command to add a column?
-- Answer: ALTER TABLE t ADD COLUMN c type;
--
-- Q4. What does DEFAULT do?
-- Answer: Supplies a value when the INSERT doesn't give one.
--
-- Q5. What does STRICT do in SQLite?
-- Answer: Makes the table enforce declared column types.
--
-- ==========================================================================
--  SUMMARY
--   • Tables have typed columns and rows of data.
--   • Choose types by how the value is used.
--   • ALTER TABLE adds/renames columns; DROP TABLE removes tables.
--   • Inspect with PRAGMA table_info or \d.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
