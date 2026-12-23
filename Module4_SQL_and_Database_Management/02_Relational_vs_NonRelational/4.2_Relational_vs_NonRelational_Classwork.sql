-- ==========================================================================
--  Unit 4.2 — Relational vs Non-Relational Databases
--  CLASSWORK (with solutions and expected results)
--  Upsynz · An initiative by Xoptooz · Module 4: SQL and Database Management · Week 4
-- ==========================================================================
--
--  Learning objectives
--   • Describe the relational model
--   • Describe document, key-value, column and graph databases
--   • Represent the same data relationally and as JSON documents
--   • Choose a database type for a scenario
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

-- A1. Relational: separate tables linked by keys
-- ----------------------------------------------
-- Customer 1 and their orders live in two tables, linked by customer_id.

SELECT customer_id, name, city FROM customers WHERE customer_id = 1;
-- Result:
--    customer_id |     name     |   city 
--   -------------+--------------+---------
--              1 | Asha Traders | Chennai
--   (1 row)

SELECT order_id, customer_id, total, status FROM orders WHERE customer_id = 1;
-- Result:
--    order_id | customer_id |  total  |   status 
--   ----------+-------------+---------+-----------
--         101 |           1 | 1250.00 | delivered
--         103 |           1 | 3890.00 | delivered
--         106 |           1 | 2100.00 | delivered
--   (3 rows)

-- A2. Joining them back together
-- ------------------------------
-- SQL combines related rows when needed.

SELECT c.name, o.order_id, o.total FROM customers c JOIN orders o ON o.customer_id = c.customer_id WHERE c.customer_id = 1;
-- Result:
--        name     | order_id |  total 
--   --------------+----------+---------
--    Asha Traders |      101 | 1250.00
--    Asha Traders |      103 | 3890.00
--    Asha Traders |      106 | 2100.00
--   (3 rows)

-- A3. The same data as one document
-- ---------------------------------
-- A document database would store the customer with orders embedded.
-- PostgreSQL can build that JSON document for us.

SELECT jsonb_pretty(jsonb_build_object(
         'id', c.customer_id, 'name', c.name, 'city', c.city,
         'orders', (SELECT jsonb_agg(jsonb_build_object('id', o.order_id, 'total', o.total, 'status', o.status) ORDER BY o.order_id)
                    FROM orders o WHERE o.customer_id = c.customer_id))) AS customer_document
FROM customers c WHERE c.customer_id = 1;
-- Result:
--            customer_document        
--   -----------------------------------
--    {
--       "id": 1,
--       "city": "Chennai",
--       "name": "Asha Traders",
--       "orders": [
--           {
--               "id": 101,
--               "total": 1250.00,
--               "status": "delivered"
--           },
--           {
--               "id": 103,
--               "total": 3890.00,
--               "status": "delivered"
--           },
--           {
--               "id": 106,
--               "total": 2100.00,
--               "status": "delivered"
--           }
--       ]
--   }
--   (1 row)

-- A4. Flexible documents inside PostgreSQL (JSONB)
-- ------------------------------------------------
-- A JSONB column can hold documents with different fields — PostgreSQL
-- mixes relational and document styles.

DROP TABLE IF EXISTS product_docs;
-- Result:
--   NOTICE:  table "product_docs" does not exist, skipping
--   DROP TABLE

CREATE TABLE product_docs (id SERIAL PRIMARY KEY, doc JSONB NOT NULL);
-- Result:
--   CREATE TABLE

INSERT INTO product_docs (doc) VALUES
 ('{"name": "T-shirt", "size": "M", "colour": "blue"}'),
 ('{"name": "Laptop", "ram_gb": 16, "ports": ["USB-C", "HDMI"]}');
-- Result:
--   INSERT 0 2

SELECT id, doc->>'name' AS name, doc->>'size' AS size, doc->>'ram_gb' AS ram_gb FROM product_docs;
-- Result:
--    id |   name  | size | ram_gb
--   ----+---------+------+--------
--     1 | T-shirt | M    | NULL  
--     2 | Laptop  | NULL | 16    
--   (2 rows)

SELECT doc->>'name' AS name FROM product_docs WHERE doc ? 'ports';
-- Result:
--     name 
--   --------
--    Laptop
--   (1 row)

-- A5. Key-value style
-- -------------------
-- A key-value store is a table of keys and values: very fast lookup by key.

DROP TABLE IF EXISTS kv_cache;
-- Result:
--   NOTICE:  table "kv_cache" does not exist, skipping
--   DROP TABLE

CREATE TABLE kv_cache (key TEXT PRIMARY KEY, value TEXT);
-- Result:
--   CREATE TABLE

INSERT INTO kv_cache VALUES ('session:42', 'logged-in'), ('cart:42', '[1, 3]');
-- Result:
--   INSERT 0 2

SELECT value FROM kv_cache WHERE key = 'session:42';
-- Result:
--      value  
--   -----------
--    logged-in
--   (1 row)

-- A6. Fixed schema vs flexible schema
-- -----------------------------------
-- A relational table rejects a column that does not exist; the JSONB
-- document above happily stored different fields.

INSERT INTO products (sku, name, price, colour) VALUES ('TS-01', 'T-shirt', 299, 'blue');
-- Expected error:
--   ERROR:  column "colour" of relation "products" does not exist

-- ==========================================================================
--  PART B — PRACTICE EXERCISES (solutions below each question)
-- ==========================================================================

-- Exercise 1
-- Show customer 3 and their orders (two queries).
-- Solution:
SELECT * FROM customers WHERE customer_id = 3;
-- Result:
--    customer_id |    name    |    city    |     email     |   phone   
--   -------------+------------+------------+---------------+------------
--              3 | Divya Mart | Coimbatore | divya@mart.in | 9123456780
--   (1 row)
SELECT * FROM orders WHERE customer_id = 3;
-- Result:
--    order_id | customer_id | emp_id | order_date |  total  |   status 
--   ----------+-------------+--------+------------+---------+-----------
--         104 |           3 |      1 | 2026-06-05 |  720.00 | shipped  
--         109 |           3 |      3 | 2026-06-18 | 4300.00 | delivered
--   (2 rows)

-- Exercise 2
-- Build a JSON document for customer 5 with their orders embedded.
-- Solution:
SELECT jsonb_build_object('id', c.customer_id, 'name', c.name, 'orders', jsonb_agg(jsonb_build_object('id', o.order_id, 'total', o.total))) AS doc FROM customers c JOIN orders o ON o.customer_id = c.customer_id WHERE c.customer_id = 5 GROUP BY c.customer_id;
-- Result:
--                                                        doc                                                     
--   --------------------------------------------------------------------------------------------------------------
--    {'id': 5, 'name': 'Lakshmi Textiles', 'orders': [{'id': 107, 'total': 5600.0}, {'id': 110, 'total': 275.0}]}
--   (1 row)

-- Exercise 3
-- Add a third product document with a 'warranty_years' field and list every
-- document's keys.
-- Solution:
INSERT INTO product_docs (doc) VALUES ('{"name": "Fridge", "warranty_years": 2}');
-- Result:
--   INSERT 0 1
SELECT id, doc->>'name' AS name, (SELECT string_agg(k, ', ') FROM jsonb_object_keys(doc) AS k) AS fields FROM product_docs;
-- Result:
--    id |   name  |        fields       
--   ----+---------+----------------------
--     1 | T-shirt | name, size, colour  
--     2 | Laptop  | name, ports, ram_gb 
--     3 | Fridge  | name, warranty_years
--   (3 rows)

-- Exercise 4
-- Store each product's price in kv_cache with keys like 'price:PEN-01',
-- then look one up.
-- Solution:
INSERT INTO kv_cache (key, value) SELECT 'price:' || sku, price::text FROM products;
-- Result:
--   INSERT 0 5
SELECT value FROM kv_cache WHERE key = 'price:BAG-01';
-- Result:
--    value 
--   --------
--    699.00
--   (1 row)

-- ==========================================================================
--  PART C — QUICK CHECK (cover the answers, then check yourself)
-- ==========================================================================
-- Q1. What links tables in a relational database?
-- Answer: Keys — a foreign key referring to a primary key.
--
-- Q2. Name the four main NoSQL types.
-- Answer: Document, key-value, column-family and graph.
--
-- Q3. Which type would you choose for banking?
-- Answer: Relational — strong ACID transactions and constraints.
--
-- Q4. What does 'flexible schema' mean?
-- Answer: Records can have different fields without changing a table
-- definition.
--
-- Q5. Give one example of a graph database use.
-- Answer: Friend recommendations or route finding.
--
-- ==========================================================================
--  SUMMARY
--   • Relational = tables + keys + SQL + fixed schema.
--   • NoSQL = documents, key-value, column-family, graph.
--   • Same data can be modelled both ways.
--   • Choose by data shape and required guarantees.
-- ==========================================================================
--  © 2026 Upsynz. All rights reserved.
