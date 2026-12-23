-- ==========================================================================
--  Unit 4.6 — Tables, Rows, Columns and Data Types
--  ASSIGNMENT
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Name: ______________________   Roll No.: __________   Date: __________
--
--  Instructions
--   • Run 00_company_database_postgresql.sql first to get fresh sample data.
--   • Answer Section A in comments (lines starting with --).
--   • Write your SQL for Sections B and C below each question.
--   • Run every query and make sure it works before submitting.
--   • Submit this .sql file with all your answers.
-- ==========================================================================

-- ==========================================================================
--  SECTION A — CONCEPT QUESTIONS (answer in comments)
-- ==========================================================================

-- A1. Explain table, row, column and data type with an example.
-- Your answer:
--
--

-- A2. List eight PostgreSQL data types with an example value for each.
-- Your answer:
--
--

-- A3. Explain SQLite's five storage classes and type affinity.
-- Your answer:
--
--

-- A4. How do you choose the data type for a column? Give four examples.
-- Your answer:
--
--

-- A5. Explain ALTER TABLE with three different uses.
-- Your answer:
--
--

-- A6. Why is NUMERIC better than REAL for money?
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Create a courses table: code VARCHAR(10) primary key, title, credits
-- INTEGER, fee NUMERIC(8,2).
-- Your SQL:



-- B2. Insert five courses in a single INSERT statement.
-- Your SQL:



-- B3. Show the structure of courses using information_schema.columns.
-- Your SQL:



-- B4. Add a start_date DATE column and set it for two courses.
-- Your SQL:



-- B5. Rename the column fee to course_fee.
-- Your SQL:



-- B6. Change the type of title to VARCHAR(120).
-- Your SQL:



-- B7. Show that inserting text into credits fails (paste the error).
-- Your SQL:



-- B8. Create a patients table for a hospital with at least six well-chosen
-- columns and types, then drop the courses table.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Design tables for an online food-delivery app (restaurants,
-- menu_items, customers, orders) with appropriate PostgreSQL types
-- (including NUMERIC, BOOLEAN, DATE/TIMESTAMP). Insert at least three rows
-- in each table and write one SELECT for each.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
