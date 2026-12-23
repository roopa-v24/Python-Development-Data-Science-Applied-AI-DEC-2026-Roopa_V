-- ==========================================================================
--  Unit 4.18 — Transactions and ACID Properties
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Group changes with BEGIN, COMMIT and ROLLBACK
--   • Use SAVEPOINT for partial undo
--   • Explain ACID with examples
--   • Write safe transactions from Python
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

-- A1. Starting balances
-- ---------------------
-- accounts has CHECK (balance >= 0).

SELECT * FROM accounts ORDER BY id;
-- Result:
--    id | owner | balance
--   ----+-------+---------
--     1 | Asha  | 5000.00
--     2 | Ravi  | 3000.00
--     3 | Divya | 1000.00
--   (3 rows)

-- A2. COMMIT: a successful transfer
-- ---------------------------------
-- Both updates become permanent together.

BEGIN;
-- Result:
--   BEGIN

UPDATE accounts SET balance = balance - 500 WHERE id = 1;
-- Result:
--   UPDATE 1

UPDATE accounts SET balance = balance + 500 WHERE id = 2;
-- Result:
--   UPDATE 1

COMMIT;
-- Result:
--   COMMIT

SELECT * FROM accounts ORDER BY id;
-- Result:
--    id | owner | balance
--   ----+-------+---------
--     1 | Asha  | 4500.00
--     2 | Ravi  | 3500.00
--     3 | Divya | 1000.00
--   (3 rows)

-- A3. ROLLBACK: undo everything
-- -----------------------------
-- Changes inside the transaction disappear.

BEGIN;
-- Result:
--   BEGIN

DELETE FROM accounts;
-- Result:
--   DELETE 3

SELECT COUNT(*) AS rows_inside_transaction FROM accounts;
-- Result:
--    rows_inside_transaction
--   -------------------------
--                          0
--   (1 row)

ROLLBACK;
-- Result:
--   ROLLBACK

SELECT COUNT(*) AS rows_after_rollback FROM accounts;
-- Result:
--    rows_after_rollback
--   ---------------------
--                      3
--   (1 row)

-- A4. Atomicity: one failure undoes the whole transfer
-- ----------------------------------------------------
-- Divya has only 1,000. The credit succeeds, the debit breaks the CHECK,
-- and PostgreSQL then refuses everything until ROLLBACK.

BEGIN;
-- Result:
--   BEGIN

UPDATE accounts SET balance = balance + 5000 WHERE id = 1;
-- Result:
--   UPDATE 1

UPDATE accounts SET balance = balance - 5000 WHERE id = 3;
-- Expected error:
--   ERROR:  new row for relation "accounts" violates check constraint "accounts_balance_check"
--   DETAIL:  Failing row contains (3, Divya, -4000.00).

SELECT * FROM accounts;
-- Expected error:
--   ERROR:  current transaction is aborted, commands ignored until end of transaction block

ROLLBACK;
-- Result:
--   ROLLBACK

SELECT * FROM accounts ORDER BY id;
-- Result:
--    id | owner | balance
--   ----+-------+---------
--     1 | Asha  | 4500.00
--     2 | Ravi  | 3500.00
--     3 | Divya | 1000.00
--   (3 rows)

-- A5. SAVEPOINT: partial undo
-- ---------------------------
-- Roll back to a marker and keep earlier work.

BEGIN;
-- Result:
--   BEGIN

INSERT INTO accounts VALUES (4, 'Kavin', 200);
-- Result:
--   INSERT 0 1

SAVEPOINT before_second;
-- Result:
--   SAVEPOINT

INSERT INTO accounts VALUES (5, 'Meena', 300);
-- Result:
--   INSERT 0 1

ROLLBACK TO SAVEPOINT before_second;
-- Result:
--   ROLLBACK

COMMIT;
-- Result:
--   COMMIT

SELECT * FROM accounts ORDER BY id;
-- Result:
--    id | owner | balance
--   ----+-------+---------
--     1 | Asha  | 4500.00
--     2 | Ravi  | 3500.00
--     3 | Divya | 1000.00
--     4 | Kavin |  200.00
--   (4 rows)

-- A6. Isolation levels
-- --------------------
-- Read Committed is PostgreSQL's default. You can choose a stricter level
-- per transaction.

SHOW transaction_isolation;
-- Result:
--    transaction_isolation
--   -----------------------
--    read committed       
--   (1 row)

BEGIN ISOLATION LEVEL SERIALIZABLE;
-- Result:
--   BEGIN

SHOW transaction_isolation;
-- Result:
--    transaction_isolation
--   -----------------------
--    serializable         
--   (1 row)

COMMIT;
-- Result:
--   COMMIT

-- A7. Try isolation with two sessions
-- -----------------------------------
-- Open TWO Query Tool tabs (two sessions):
--   Tab 1: BEGIN; UPDATE accounts SET balance = 0 WHERE id = 3;   (don't
--   commit yet)
--   Tab 2: SELECT balance FROM accounts WHERE id = 3;              → still
--   the old value (no dirty read)
--   Tab 1: COMMIT;
--   Tab 2: SELECT balance FROM accounts WHERE id = 3;              → now 0

SELECT 'Run the two-tab experiment described above' AS tip;
-- Result:
--                       tip                    
--   --------------------------------------------
--    Run the two-tab experiment described above
--   (1 row)

-- A8. A reusable transfer procedure
-- ---------------------------------
-- A stored procedure keeps the rule in the database. It raises an error
-- (and the CALL is rolled back) if funds are insufficient.

CREATE OR REPLACE PROCEDURE transfer(src INTEGER, dst INTEGER, amount NUMERIC)
LANGUAGE plpgsql AS $$
BEGIN
    IF amount <= 0 THEN
        RAISE EXCEPTION 'Amount must be positive';
    END IF;
    UPDATE accounts SET balance = balance - amount WHERE id = src;
    UPDATE accounts SET balance = balance + amount WHERE id = dst;
END $$;
-- Result:
--   CREATE PROCEDURE

CALL transfer(2, 3, 250);
-- Result:
--   CALL

CALL transfer(3, 1, 999999);
-- Expected error:
--   ERROR:  new row for relation "accounts" violates check constraint "accounts_balance_check"
--   DETAIL:  Failing row contains (3, Divya, -998749.00).

SELECT * FROM accounts ORDER BY id;
-- Result:
--    id | owner | balance
--   ----+-------+---------
--     1 | Asha  | 4500.00
--     2 | Ravi  | 3250.00
--     3 | Divya | 1250.00
--     4 | Kavin |  200.00
--   (4 rows)

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Transfer 1,000 from account 2 to account 1 in one transaction.
-- Solution:
BEGIN;
-- Result:
--   BEGIN
UPDATE accounts SET balance = balance - 1000 WHERE id = 2;
-- Result:
--   UPDATE 1
UPDATE accounts SET balance = balance + 1000 WHERE id = 1;
-- Result:
--   UPDATE 1
COMMIT;
-- Result:
--   COMMIT
SELECT * FROM accounts ORDER BY id;
-- Result:
--    id | owner | balance
--   ----+-------+---------
--     1 | Asha  | 5500.00
--     2 | Ravi  | 2250.00
--     3 | Divya | 1250.00
--     4 | Kavin |  200.00
--   (4 rows)

-- Exercise 2
-- Add 100 to every balance, then ROLLBACK and check the total is unchanged.
-- Solution:
SELECT SUM(balance) AS total_before FROM accounts;
-- Result:
--    total_before
--   --------------
--         9200.00
--   (1 row)
BEGIN;
-- Result:
--   BEGIN
UPDATE accounts SET balance = balance + 100;
-- Result:
--   UPDATE 4
ROLLBACK;
-- Result:
--   ROLLBACK
SELECT SUM(balance) AS total_after FROM accounts;
-- Result:
--    total_after
--   -------------
--        9200.00
--   (1 row)

-- Exercise 3
-- Consistency: show that transfers never change the total money in the
-- bank.
-- Solution:
SELECT SUM(balance) AS total_money FROM accounts;
-- Result:
--    total_money
--   -------------
--        9200.00
--   (1 row)

-- Exercise 4
-- Use the transfer procedure with a negative amount and read the error.
-- Solution:
CALL transfer(1, 2, -50);
-- Expected error:
--   ERROR:  Amount must be positive

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. What does atomicity guarantee?
-- Answer: All statements in a transaction succeed together, or none take
-- effect.
--
-- Q2. What does durability guarantee?
-- Answer: Committed changes survive crashes and restarts.
--
-- Q3. ROLLBACK vs ROLLBACK TO savepoint?
-- Answer: ROLLBACK undoes the whole transaction; ROLLBACK TO undoes back to
-- the savepoint only.
--
-- Q4. PostgreSQL default isolation level?
-- Answer: Read Committed.
--
-- Q5. What happens to later statements after an error inside BEGIN … in
-- PostgreSQL?
-- Answer: They are refused ('current transaction is aborted') until you
-- ROLLBACK.
--
-- ==========================================================================
--  SUMMARY
--   • A transaction is all-or-nothing.
--   • BEGIN → COMMIT / ROLLBACK; SAVEPOINT for partial undo.
--   • ACID: Atomicity, Consistency, Isolation, Durability.
--   • Procedures can keep business rules (like transfers) inside the database.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
