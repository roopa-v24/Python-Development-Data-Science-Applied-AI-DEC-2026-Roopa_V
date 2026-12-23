-- ==========================================================================
--  Unit 4.5 — Database Creation and Management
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

-- A1. Explain the hierarchy server → database → schema → table.
-- Your answer:
--
--

-- A2. Write SQL to create, rename and drop a database.
-- Your answer:
--
--

-- A3. What are roles and privileges? Explain GRANT and REVOKE.
-- Your answer:
--
--

-- A4. Why should applications not connect as postgres?
-- Your answer:
--
--

-- A5. Explain how to back up and restore a PostgreSQL database.
-- Your answer:
--
--

-- A6. How do database management tasks differ between SQLite and
-- PostgreSQL?
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Create a database called library_mgmt (then connect to it in pgAdmin
-- and paste a screenshot path or note).
-- Your SQL:



-- B2. Rename library_mgmt to city_library.
-- Your SQL:



-- B3. Create a schema reports and a table reports.daily_sales (sale_date
-- DATE, amount NUMERIC(10,2)).
-- Your SQL:



-- B4. Insert three rows into reports.daily_sales and select them using the
-- schema name.
-- Your SQL:



-- B5. Create a role librarian that can SELECT, INSERT and UPDATE all tables
-- in public, but not DELETE.
-- Your SQL:



-- B6. Prove the privileges of librarian using has_table_privilege.
-- Your SQL:



-- B7. Write (as comments) the terminal commands to back up your database
-- with pg_dump and restore it into a new database.
-- Your SQL:



-- B8. Drop the schema reports and everything in it, then confirm it is
-- gone.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Set up a mini multi-user environment: schemas sales and hr, a role
-- sales_app that can only read and write tables in sales, a role hr_app for
-- hr, and one table in each schema. Prove with has_table_privilege that
-- each role cannot touch the other schema's table.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
