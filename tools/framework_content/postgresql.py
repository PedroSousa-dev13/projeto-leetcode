"""Conteudo do track PostgreSQL (FW-2/FW-3). Ver tools/build-framework-modules.py."""

MODULES = [
    {
        "title": "Queries that answer questions",
        "description": "SELECT, WHERE, ORDER BY and the NULL rules that surprise everyone.",
        "reading": [
            "A query expresses a question: which rows (WHERE), which columns (the select list), in what order (ORDER BY) and how many (LIMIT). The database decides how to answer it, which is why the same question can be fast or slow.",
            "NULL is not a value: it is the absence of one. Any comparison with NULL yields unknown, so a WHERE clause drops those rows and IS NULL is the only way to test for it.",
        ],
        "why": "Almost every wrong report comes from a filter that silently dropped NULL rows or an ORDER BY that was not deterministic. Reading a query as a question, not as a recipe, is the habit that prevents both.",
        "use_cases": [
            ("Reports", "A filtered, ordered and limited list is the shape of most screens."),
            ("Checks", "A COUNT with the right filter answers \"how many\" without loading the rows."),
        ],
        "sections": [
            (
                "Filter, order, limit",
                "Only the listed columns travel, in the requested order, and the limit bounds the work.",
                """SELECT id, name, price
FROM items
WHERE price > 10 AND name IS NOT NULL
ORDER BY price DESC, id
LIMIT 20;""",
                " id | name  | price\n----+-------+-------\n  7 | bolt  | 12.50\n  3 | nut   | 11.00\n(2 rows)",
            ),
            (
                "NULL in comparisons",
                "The comparison is unknown, so the row is not returned.",
                """SELECT count(*) FROM items WHERE price <> 10;  -- 8
SELECT count(*) FROM items WHERE price = 10;   -- 1
SELECT count(*) FROM items WHERE price IS NULL; -- 2
SELECT count(*) FROM items;                     -- 11""",
                "8 + 1 + 2 = 11: the NULL rows match neither <> nor =",
            ),
        ],
        "mistakes": [
            (
                "Filtering with != and forgetting NULL",
                "price != 10 excludes the rows where price is NULL, which are often the ones you meant to include.",
                "Write (price <> 10 OR price IS NULL) when the absence also counts.",
            ),
            (
                "Ordering by a non-unique column only",
                "Two rows with the same price can swap between runs, so paging repeats or skips rows.",
                "Add a tie-breaker such as the primary key to make the order total.",
            ),
        ],
        "challenge": (
            "Why is a row missing?",
            "SELECT * FROM items WHERE status <> 'archived' returns 40 of 45 rows, and 5 rows have status NULL. What happened?",
            "The NULL rows are unknown, not different.",
            "The comparison with NULL is unknown, so those rows are excluded; add OR status IS NULL to include them.",
        ),
        "key_points": [
            "WHERE filters rows, ORDER BY sorts them, LIMIT bounds them.",
            "NULL comparisons yield unknown, never true.",
            "IS NULL is the only test for absence.",
            "COUNT(*) counts rows; COUNT(col) skips NULLs.",
            "A total order needs a tie-breaker.",
        ],
        "questions": [
            ("What does WHERE price <> 10 do with a NULL price?", "Excludes the row, because the comparison is unknown", ["Includes the row", "Raises an error", "Treats NULL as zero"], "SQL uses three-valued logic, so a comparison with NULL is unknown and the row is filtered out.", 0),
            ("How do you test that a column is empty?", "col IS NULL", ["col = NULL", "col == NULL", "ISNULL(col) only"], "Equality with NULL is never true, so the dedicated predicate is the only correct test.", 1),
            ("What is the difference between COUNT(*) and COUNT(col)?", "COUNT(col) ignores NULL values", ["They are identical", "COUNT(*) ignores duplicates", "COUNT(col) counts distinct values"], "COUNT(*) counts rows while COUNT(col) counts the rows where the column is not NULL.", 2),
            ("Why add the primary key to ORDER BY?", "It makes the order total so paging is stable", ["It makes the query faster", "It removes duplicates", "It sorts NULLs first"], "Without a unique tie-breaker, rows with equal sort values can appear in any order.", 3),
            ("Which clause limits the number of returned rows?", "LIMIT", ["WHERE", "HAVING", "OFFSET only"], "LIMIT bounds the result; OFFSET skips rows and is usually paired with it.", 1),
            ("What does ORDER BY price DESC, id do?", "Sorts by price descending and breaks ties by id", ["Sorts by id first", "Removes the duplicates", "Groups by price"], "The second key decides only when the first is equal, which is what makes the order deterministic.", 2),
            ("What does SELECT DISTINCT remove?", "Duplicate rows in the result", ["NULL values", "Rows without a primary key", "Duplicate indexes"], "DISTINCT compares the whole selected row, so two rows that differ in any column both stay.", 3),
            ("Why is SELECT * a poor habit in application queries?", "It transfers columns nobody uses and breaks when the table changes", ["It is invalid SQL", "It ignores the WHERE clause", "It disables the indexes"], "Naming the columns keeps the payload small and the result stable across schema changes.", 0),
        ],
    },
    {
        "title": "Joins and aggregation",
        "description": "Combine tables, group rows and filter groups without counting wrong.",
        "reading": [
            "A join combines rows from two tables on a condition. INNER keeps only matches, LEFT keeps every left row and fills the missing right columns with NULL, and the filter placement decides whether it behaves like an inner join.",
            "GROUP BY collapses rows into groups, aggregate functions compute one value per group, and HAVING filters the groups after aggregation, unlike WHERE which filters rows before it.",
        ],
        "why": "Aggregation is where reports go subtly wrong: a join that multiplies rows inflates a SUM, and a WHERE on the right table turns a LEFT join into an inner one. Both produce plausible numbers that are simply incorrect.",
        "use_cases": [
            ("Totals per category", "GROUP BY with SUM answers the dashboard question in one query."),
            ("Rows with no children", "A LEFT join plus IS NULL finds parents without children."),
        ],
        "sections": [
            (
                "LEFT join and the filter trap",
                "The condition on the right table belongs in the join, not in WHERE.",
                """-- keeps categories with no items
SELECT c.name, count(i.id) AS items
FROM categories c
LEFT JOIN items i ON i.category_id = c.id
GROUP BY c.name
ORDER BY items DESC;

-- turns it into an inner join
SELECT c.name, count(i.id)
FROM categories c
LEFT JOIN items i ON i.category_id = c.id
WHERE i.price > 0
GROUP BY c.name;""",
                "First query returns every category, with 0 for the empty ones\nSecond drops the categories without items",
            ),
            (
                "HAVING filters groups",
                "WHERE cannot see the aggregate; HAVING runs after the grouping.",
                """SELECT category_id, sum(price) AS total
FROM items
WHERE price IS NOT NULL
GROUP BY category_id
HAVING sum(price) > 100
ORDER BY total DESC;""",
                " category_id | total\n-------------+--------\n           3 | 250.00\n(1 row)",
            ),
        ],
        "mistakes": [
            (
                "Joining two one-to-many tables and summing",
                "The join multiplies the rows, so SUM counts each parent value once per child.",
                "Aggregate in a subquery or a CTE and join the pre-aggregated results.",
            ),
            (
                "Putting a right-table condition in WHERE after a LEFT join",
                "The NULL rows fail the condition and the outer join becomes an inner one.",
                "Move the condition into the ON clause, or use a subquery.",
            ),
        ],
        "challenge": (
            "Why is the total doubled?",
            "An order has 3 items and 2 payments. A query joins both and sums line totals; the result is twice the real amount. What is the cause?",
            "The join produces 3 x 2 rows per order.",
            "The two one-to-many joins multiply; aggregate each table separately, then join the aggregates.",
        ),
        "key_points": [
            "INNER keeps matches; LEFT keeps all left rows.",
            "A right-table filter in WHERE kills a LEFT join.",
            "GROUP BY defines the groups, HAVING filters them.",
            "A join over two one-to-many tables multiplies rows.",
            "Aggregate first, then join, when totals must be correct.",
        ],
        "questions": [
            ("Which join keeps rows from the left table with no match?", "LEFT JOIN", ["INNER JOIN", "CROSS JOIN", "FULL JOIN only"], "LEFT JOIN fills the missing right columns with NULL, which is why IS NULL finds the unmatched parents.", 0),
            ("Where does a condition on the right table of a LEFT join belong to keep unmatched rows?", "In the ON clause", ["In WHERE", "In HAVING", "In ORDER BY"], "A WHERE condition is applied after the join and rejects the NULL rows, so the outer join becomes inner.", 1),
            ("What does HAVING filter?", "Groups, after aggregation", ["Rows, before aggregation", "Columns", "Indexes"], "WHERE sees individual rows; HAVING sees the aggregate result of each group.", 2),
            ("Why can joining two one-to-many tables inflate a SUM?", "The join multiplies the rows before the aggregate", ["SUM is not associative", "The columns are not indexed", "NULL values are counted"], "Each left row appears once per matching right row, so the aggregate sees duplicates.", 3),
            ("What does count(i.id) return for a category with no items in a LEFT join?", "0", ["NULL", "1", "A duplicate row"], "count of the column ignores NULL, and the unmatched right side is all NULL.", 1),
            ("Which aggregate counts distinct customers?", "count(DISTINCT customer_id)", ["count(customer_id)", "sum(customer_id)", "max(customer_id)"], "DISTINCT inside the aggregate removes duplicates before counting.", 2),
            ("What does CROSS JOIN produce?", "Every combination of rows from both tables", ["Only matching rows", "Only unmatched rows", "One row per table"], "It is the cartesian product, useful for generating combinations and dangerous on large tables.", 3),
            ("Why use a CTE before aggregating two tables?", "Each table is aggregated without being multiplied by the other", ["CTEs are faster than joins", "CTEs cannot be joined", "It removes NULLs automatically"], "Pre-aggregating keeps the grain of each result, so the final join does not duplicate values.", 0),
        ],
    },
    {
        "title": "Schema, constraints and migrations",
        "description": "Design tables that refuse bad data and evolve them without downtime.",
        "reading": [
            "The schema is the first line of integrity: NOT NULL, UNIQUE, PRIMARY KEY, FOREIGN KEY and CHECK reject bad data before any application code runs. A primary key also gives the table its identity for joins.",
            "Migrations are versioned SQL files applied in order. PostgreSQL runs DDL inside a transaction, so a failed migration rolls back cleanly, but some operations still need care on a live table.",
        ],
        "why": "A constraint that is missing is a bug that writes bad rows for months. Adding it later means cleaning data first, so the cheapest moment to enforce a rule is when the column is created.",
        "use_cases": [
            ("Money and counts", "CHECK (price >= 0) stops a negative value at the source."),
            ("Referential integrity", "A foreign key prevents an item pointing at a deleted category."),
        ],
        "sections": [
            (
                "A table with its rules",
                "Every constraint is enforced by the database, not by the caller.",
                """CREATE TABLE items (
    id        bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name      text        NOT NULL CHECK (length(name) > 0),
    price     numeric(10,2) NOT NULL CHECK (price >= 0),
    category_id bigint    REFERENCES categories(id) ON DELETE RESTRICT,
    created_at timestamptz NOT NULL DEFAULT now()
);

CREATE UNIQUE INDEX items_name_unique ON items (lower(name));""",
                "INSERT a NULL name -> null value in column \"name\" violates not-null constraint\nINSERT a negative price -> violates check constraint \"items_price_check\"",
            ),
            (
                "A migration that adds a column safely",
                "The column starts nullable, is backfilled in batches, then the constraint is added.",
                """ALTER TABLE items ADD COLUMN sku text;

UPDATE items SET sku = 'legacy-' || id WHERE sku IS NULL;

ALTER TABLE items ALTER COLUMN sku SET NOT NULL;
CREATE UNIQUE INDEX CONCURRENTLY items_sku_key ON items (sku);""",
                "No long lock on items: the index is built without blocking writes",
            ),
        ],
        "mistakes": [
            (
                "Storing a status as free text",
                "Typos create new statuses that no query expects.",
                "Use a CHECK or an enum type and validate at the boundary.",
            ),
            (
                "Adding a NOT NULL column with no default on a large table",
                "The migration rewrites the table and holds a lock for the duration.",
                "Add it nullable, backfill in batches, then set the constraint.",
            ),
        ],
        "challenge": (
            "Which constraint catches the bug?",
            "An application writes an order with quantity 0 and the invoice shows nothing. Where should the rule live?",
            "Application validation can be bypassed.",
            "A CHECK (quantity > 0) on the table, with the application validation as a friendly message on top.",
        ),
        "key_points": [
            "Constraints enforce integrity at the database.",
            "A primary key identifies a row; a foreign key links tables.",
            "ON DELETE decides what happens to children.",
            "DDL runs in a transaction in PostgreSQL.",
            "CREATE INDEX CONCURRENTLY avoids blocking writes.",
        ],
        "questions": [
            ("What does a FOREIGN KEY guarantee?", "The referenced row exists, or the write is rejected", ["The join is faster", "The column is unique", "The table is sorted"], "The constraint checks the parent row on insert and update, and the action on delete is chosen with ON DELETE.", 0),
            ("What does CHECK (price >= 0) prevent?", "Negative values, rejected at the database", ["NULL values only", "Duplicate prices", "Large prices"], "The check runs on every insert and update, so no code path can store a negative price.", 1),
            ("What happens when a migration fails halfway?", "It rolls back if the DDL is inside a transaction", ["The database is left half-changed", "The migration is skipped", "The table is dropped"], "PostgreSQL supports transactional DDL, so the statements are all-or-nothing.", 2),
            ("Why does CREATE INDEX CONCURRENTLY matter on a live table?", "It builds the index without blocking writes", ["It builds the index faster", "It creates a unique constraint", "It avoids the WAL"], "The regular form takes a lock that blocks writes for the duration of the build.", 3),
            ("What does ON DELETE RESTRICT do?", "Prevents deleting a parent that still has children", ["Deletes the children", "Sets the children to NULL", "Ignores the constraint"], "RESTRICT turns the delete into an error, which protects the data from an accidental cascade.", 1),
            ("Why add a NOT NULL column as nullable first?", "It avoids a table rewrite and a long lock", ["NOT NULL cannot be added later", "Nullable columns are faster", "It skips validation"], "The backfill happens in batches, and the constraint is added once the data is clean.", 2),
            ("Which type should money use?", "numeric with a fixed scale", ["real", "double precision", "text"], "Binary floating point cannot represent cents exactly, so numeric is the safe choice.", 3),
            ("What does a unique index on lower(name) enforce?", "Case-insensitive uniqueness", ["Only exact duplicates", "A sorted table", "A foreign key"], "The expression index makes the comparison on the normalised value, which is what the constraint checks.", 0),
        ],
    },
    {
        "title": "Indexes and EXPLAIN",
        "description": "Make the queries fast and prove it with the plan, not with a guess.",
        "reading": [
            "An index is a sorted structure that lets the planner find rows without scanning the table. The planner chooses between a sequential scan and an index scan based on statistics, selectivity and cost.",
            "EXPLAIN ANALYZE runs the query and shows the actual time and row counts per node. A nested loop over a large set or a sequential scan on a filtered column is the plan telling you what is wrong.",
        ],
        "why": "Indexes are the main lever on query latency, and the wrong one costs writes without helping reads. The plan is the only honest answer to \"why is this slow\".",
        "use_cases": [
            ("Lookup by id", "The primary key index makes a single-row fetch constant time."),
            ("Filtered lists", "A composite index covers the filter and the order in one structure."),
        ],
        "sections": [
            (
                "Reading a plan",
                "The scan type, the estimated rows and the actual time are the three things to read first.",
                """EXPLAIN ANALYZE
SELECT id, name FROM items WHERE category_id = 3 ORDER BY created_at DESC LIMIT 20;

Limit  (cost=0.43..8.12 rows=20 width=28) (actual time=0.021..0.064 rows=20 loops=1)
  ->  Index Scan using items_category_created_idx on items
        (cost=0.43..392.10 rows=950 width=28) (actual time=0.019..0.058 rows=20 loops=1)
        Index Cond: (category_id = 3)
Planning Time: 0.120 ms
Execution Time: 0.081 ms""",
                "The composite index satisfies the filter and the order, so only 20 rows are read",
            ),
            (
                "A composite index in the right order",
                "Equality first, then the column used for ordering.",
                """CREATE INDEX items_category_created_idx
    ON items (category_id, created_at DESC);

-- served by the same index
SELECT id FROM items WHERE category_id = 3 ORDER BY created_at DESC LIMIT 20;

-- not served: the leading column is missing
SELECT id FROM items WHERE created_at > now() - interval '1 day';""",
                "The second query falls back to a sequential scan or another index",
            ),
        ],
        "mistakes": [
            (
                "Indexing every column",
                "Each index slows inserts and updates and takes space, and the planner ignores most of them.",
                "Index the filters and joins that the slow queries actually use, and check with EXPLAIN.",
            ),
            (
                "Reading only the estimated cost",
                "Estimates can be wrong after a bulk load; only EXPLAIN ANALYZE shows the real rows and time.",
                "Compare estimated and actual rows to spot stale statistics, then run ANALYZE.",
            ),
        ],
        "challenge": (
            "Why is the index ignored?",
            "There is an index on email, but WHERE lower(email) = 'a@b.c' does a sequential scan. Why, and what fixes it?",
            "The index is on the raw column, the query filters an expression.",
            "Create an expression index on lower(email), or store the normalised value in its own column.",
        ),
        "key_points": [
            "An index trades write cost for read speed.",
            "Composite indexes serve the leading columns.",
            "EXPLAIN ANALYZE shows real rows and time.",
            "An expression in the filter needs a matching index.",
            "Stale statistics lead to bad plans.",
        ],
        "questions": [
            ("What does EXPLAIN ANALYZE add over EXPLAIN?", "It runs the query and shows the actual time and rows", ["It creates the indexes", "It caches the plan", "It rewrites the query"], "The estimates come from statistics; the actual values come from the execution.", 0),
            ("Which filter can use an index on (category_id, created_at)?", "category_id = 3, and both columns together", ["created_at alone", "name alone", "price > 10"], "A composite index is usable from its leading column; a query that skips it usually cannot use the index.", 1),
            ("Why does WHERE lower(email) = ... ignore an index on email?", "The index stores the raw value, not the expression", ["lower() disables indexes globally", "The column is text", "The planner never uses indexes for text"], "The expression needs its own index on lower(email), or a column that already holds the normalised value.", 2),
            ("What does a sequential scan mean?", "The planner decided reading the whole table is cheaper", ["The index is corrupt", "The query is invalid", "The table has no primary key"], "For a large fraction of the rows, a scan beats random access through an index.", 3),
            ("What is the cost of adding an index?", "Slower inserts, updates and deletes, plus storage", ["Slower selects", "A larger WAL only", "Nothing measurable"], "Every write maintains every index, so unused indexes are pure overhead.", 1),
            ("What does a partial index such as WHERE status = 'open' achieve?", "A smaller index for the queries that filter on that condition", ["A unique constraint", "A foreign key", "A materialised view"], "The index only covers the matching rows, which keeps it small and cheap to maintain.", 2),
            ("Why run ANALYZE after a bulk load?", "The planner needs fresh statistics to choose a good plan", ["It rebuilds the indexes", "It commits the transaction", "It vacuums the table"], "Stale statistics make the estimated row counts wrong, which leads to the wrong join strategy.", 3),
            ("What does an index-only scan mean?", "All needed columns come from the index, without visiting the table", ["The table is empty", "The query returns one row", "The index is unique"], "A covering index lets the visibility map answer the query from the index alone.", 0),
        ],
    },
    {
        "title": "Transactions and isolation",
        "description": "Group changes atomically and know what concurrent readers may see.",
        "reading": [
            "A transaction groups statements: COMMIT makes them visible together and ROLLBACK discards them. PostgreSQL uses MVCC, so readers do not block writers and each statement sees a consistent snapshot.",
            "The isolation level decides what a concurrent transaction may observe. READ COMMITTED is the default and allows a value to change between two statements; REPEATABLE READ keeps one snapshot; SERIALIZABLE can abort with a serialization failure that the application must retry.",
        ],
        "why": "Concurrency bugs do not appear in tests with one user. Choosing the isolation level and the lock deliberately is the difference between a correct balance and a lost update.",
        "use_cases": [
            ("Money transfers", "Debit and credit commit together or not at all."),
            ("Counters", "SELECT ... FOR UPDATE serialises the read-modify-write."),
        ],
        "sections": [
            (
                "An atomic transfer",
                "The two statements are one unit; a failure in the middle leaves nothing behind.",
                """BEGIN;

UPDATE accounts SET balance = balance - 100 WHERE id = 1;
UPDATE accounts SET balance = balance + 100 WHERE id = 2;

COMMIT;""",
                "Both rows change or neither does",
            ),
            (
                "A read-modify-write that needs a lock",
                "Under READ COMMITTED, two transactions can read the same value and one update is lost.",
                """BEGIN;

SELECT balance FROM accounts WHERE id = 1 FOR UPDATE;  -- locks the row
-- application computes the new balance
UPDATE accounts SET balance = 90 WHERE id = 1;

COMMIT;""",
                "The second transaction waits until the first commits, then reads the new value",
            ),
        ],
        "mistakes": [
            (
                "Holding a transaction open while waiting for a user",
                "The locks and the snapshot live for the whole time, blocking other writers and bloating the table.",
                "Keep transactions short: read, compute outside, then open a transaction for the writes.",
            ),
            (
                "Ignoring a serialization failure",
                "SERIALIZABLE aborts one of the conflicting transactions with 40001, and the app reports an error to the user.",
                "Catch SQLSTATE 40001 and retry the whole transaction.",
            ),
        ],
        "challenge": (
            "Which level prevents the lost update?",
            "Two sessions read balance 100 and both write 90. READ COMMITTED allows it. What stops it?",
            "Either a lock or a stricter level.",
            "SELECT ... FOR UPDATE before the read, or SERIALIZABLE with a retry on 40001.",
        ),
        "key_points": [
            "A transaction is all-or-nothing.",
            "MVCC lets readers and writers work concurrently.",
            "READ COMMITTED sees a new snapshot per statement.",
            "FOR UPDATE serialises a read-modify-write.",
            "SERIALIZABLE may abort and must be retried.",
        ],
        "questions": [
            ("What does ROLLBACK do?", "Discards every change made since BEGIN", ["Commits the changes", "Closes the connection", "Deletes the table"], "The transaction is undone as a unit, which is what makes a partial failure safe.", 0),
            ("Which isolation level does PostgreSQL use by default?", "READ COMMITTED", ["SERIALIZABLE", "REPEATABLE READ", "READ UNCOMMITTED"], "Each statement sees a fresh snapshot of committed data, which still allows a value to change between statements.", 1),
            ("What does SELECT ... FOR UPDATE do?", "Locks the selected rows until the transaction ends", ["Reads without locking", "Skips the transaction", "Creates an index"], "The lock blocks other writers, so a read-modify-write cannot interleave.", 2),
            ("When does a SERIALIZABLE transaction fail?", "When it conflicts with a concurrent one, with SQLSTATE 40001", ["When a table is large", "When a row is locked", "When the query has no index"], "The level detects a conflict and aborts one transaction, so the application must retry it.", 3),
            ("What does MVCC give readers?", "A consistent snapshot without blocking writers", ["A global lock", "A copy of the table", "Reads of uncommitted data"], "Each transaction sees a snapshot, so reads and writes proceed concurrently.", 1),
            ("Why keep transactions short?", "Long ones hold locks and prevent cleanup of old row versions", ["They use more CPU", "They disable indexes", "They cannot be rolled back"], "Open transactions delay vacuum and block concurrent writers, which shows up as latency spikes.", 2),
            ("What is a lost update?", "Two transactions read the same value and the second overwrites the first", ["A deleted row", "A duplicate key", "A rolled-back commit"], "Without a lock or a check, the second write is based on stale data and one change disappears.", 3),
            ("Which statement makes the changes visible to others?", "COMMIT", ["BEGIN", "SELECT", "VACUUM"], "Until commit, the changes belong to the transaction and no other session sees them.", 0),
        ],
    },
]
