-- ==========================================================================
--  Unit 4.18 — Transactions and ACID Properties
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

-- A1. What is a transaction? Explain with a banking example.
-- Your answer:
--
--

-- A2. Explain each ACID property with an example.
-- Your answer:
--
--

-- A3. Differentiate COMMIT, ROLLBACK and SAVEPOINT.
-- Your answer:
--
--

-- A4. Explain dirty reads, non-repeatable reads and phantom reads.
-- Your answer:
--
--

-- A5. List the four isolation levels and what each prevents.
-- Your answer:
--
--

-- A6. How does Python's sqlite3 handle transactions with with con:?
-- Your answer:
--
--

-- ==========================================================================
--  SECTION B — SQL TASKS
-- ==========================================================================

-- B1. Transfer 300 from account 1 to account 3 in a transaction and show
-- the balances.
-- Your SQL:



-- B2. Start a transaction, delete one account, ROLLBACK and show that it is
-- restored.
-- Your SQL:



-- B3. Use a SAVEPOINT to keep the first of two inserts and undo the second.
-- Your SQL:



-- B4. Attempt a transfer that would make a balance negative inside BEGIN …
-- and show what happens to the following statements; finish with ROLLBACK.
-- Your SQL:



-- B5. Run the two-tab experiment from the classwork and paste what each tab
-- showed.
-- Your SQL:



-- B6. Start a transaction with ISOLATION LEVEL REPEATABLE READ and show the
-- level with SHOW.
-- Your SQL:



-- B7. Add a stock column to products and write a checkout transaction that
-- inserts an order, its items and reduces stock.
-- Your SQL:



-- B8. Write (as comments) what could go wrong if the checkout were not in a
-- transaction.
-- Your SQL:



-- ==========================================================================
--  SECTION C — CHALLENGE
-- ==========================================================================

-- C1. Build a mini ATM in SQL: a transactions_log table and three
-- procedures (deposit, withdraw, transfer) that update balances and write a
-- log row, raising errors for invalid amounts or insufficient funds. Run
-- six CALLs including two that must fail, then show final balances and the
-- log.
-- Your SQL:




-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
