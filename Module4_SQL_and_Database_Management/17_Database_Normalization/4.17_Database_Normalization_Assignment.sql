-- ==========================================================================
--  Unit 4.17 — Database Normalization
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

-- A1. What is normalization? Why is it needed?
-- Your answer:
--
--

-- A2. Explain insert, update and delete anomalies with examples.
-- Your answer:
--
--

-- A3. Explain 1NF, 2NF and 3NF with one example each.
-- Your answer:
--
--

-- A4. What is a functional dependency? What is a transitive dependency?
-- Your answer:
--
--

-- A5. What is BCNF? How does it differ from 3NF?
-- Your answer:
--
--

-- A6. What is denormalization and when is it acceptable?
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Create an unnormalized library_raw table (member, member_phone, books
-- as comma-separated text, issue_date) with four rows.
-- Your SQL:



-- B2. Demonstrate an update anomaly in library_raw.
-- Your SQL:



-- B3. Write a query that shows library_raw in 1NF (one book per row).
-- Your SQL:



-- B4. Write (as comments) the functional dependencies you find.
-- Your SQL:



-- B5. Create normalized tables members, books and issues in 3NF with keys.
-- Your SQL:



-- B6. Move the data from library_raw into the normalized tables using
-- INSERT … SELECT.
-- Your SQL:



-- B7. Write a join query that recreates the original view from the
-- normalized tables (use STRING_AGG).
-- Your SQL:



-- B8. Show that updating a member's phone now needs only one UPDATE.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Normalize this hospital sheet to 3NF: (patient_id, patient_name,
-- patient_phone, doctor_name, doctor_specialisation, visit_date, medicines
-- as a list). Create the tables with keys and constraints, insert data for
-- at least 5 visits, and write a query listing each visit with patient,
-- doctor and medicines.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
