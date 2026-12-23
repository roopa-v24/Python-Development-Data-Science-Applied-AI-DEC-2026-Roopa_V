-- ==========================================================================
--  Unit 4.2 — Relational vs Non-Relational Databases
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

-- A1. Explain the relational model with an example.
-- Your answer:
--
--

-- A2. Explain the four types of NoSQL databases with one product each.
-- Your answer:
--
--

-- A3. Compare relational and non-relational databases under six headings.
-- Your answer:
--
--

-- A4. What is a schema? Contrast fixed and flexible schemas.
-- Your answer:
--
--

-- A5. Which database type suits (a) an online exam portal, (b) a chat app's
-- online status, (c) a social network? Justify.
-- Your answer:
--
--

-- A6. Why do many companies use both SQL and NoSQL databases?
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Show each customer with the number of orders they have placed.
-- Your SQL:



-- B2. Build one JSON document per customer with their orders embedded (use
-- jsonb_build_object and jsonb_agg).
-- Your SQL:



-- B3. Show the products bought in order 103 by joining order_items and
-- products.
-- Your SQL:



-- B4. Build a JSON document for order 103 that includes its products and
-- quantities.
-- Your SQL:



-- B5. Create a table student_docs with a JSONB column and insert three
-- students with different fields.
-- Your SQL:



-- B6. Query student_docs to show only students that have an 'email' field.
-- Your SQL:



-- B7. Create a key-value table and store three settings (theme, language,
-- page_size); look one up.
-- Your SQL:



-- B8. Try inserting into a column that does not exist and paste the error
-- as a comment.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Model a small social network both ways: (1) relational tables users
-- and follows with SQL to find whom user 1 follows and who follows user 1;
-- (2) the same data stored as one JSONB document per user with a 'follows'
-- array, with a query that answers the same two questions.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
