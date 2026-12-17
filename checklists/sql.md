# SQL — Database and ORM performance (N+1 included)

Owner prompt: database. References: PG, DJANGO (thematic).

**Domain evidence gate:** Evidence shows bounded query count, resource use and plan behavior for agreed workload/threshold; missing runtime evidence is not PASS.

### SQL-01
- **Control:** Inspect loops, serializers, properties, templates, GraphQL resolvers and related-object accesses for N+1 patterns.
- **Verify:** Trace ORM/SQL and query plans; run approved query-count/plan tests at representative scales.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Evidence shows bounded query count, resource use and plan behavior for agreed workload/threshold; missing runtime evidence is not PASS.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-02
- **Control:** Use approved query tracing with controlled fixtures of increasing size; measure query counts and verify expected growth or constant query behavior.
- **Verify:** Trace ORM/SQL and query plans; run approved query-count/plan tests at representative scales.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Evidence shows bounded query count, resource use and plan behavior for agreed workload/threshold; missing runtime evidence is not PASS.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-03
- **Control:** Review eager loading (select_related/prefetch_related or equivalent) for appropriate joins, cardinality and memory trade-offs.
- **Verify:** Trace ORM/SQL and query plans; run approved query-count/plan tests at representative scales.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Evidence shows bounded query count, resource use and plan behavior for agreed workload/threshold; missing runtime evidence is not PASS.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-04
- **Control:** Check unbounded result sets, excessive select columns, lazy iteration and inappropriate in-memory filtering.
- **Verify:** Trace ORM/SQL and query plans; run approved query-count/plan tests at representative scales.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Evidence shows bounded query count, resource use and plan behavior for agreed workload/threshold; missing runtime evidence is not PASS.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-05
- **Control:** Verify query indexes match high-volume filters, join keys, ordering, uniqueness and access patterns.
- **Verify:** Trace ORM/SQL and query plans; run approved query-count/plan tests at representative scales.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Evidence shows bounded query count, resource use and plan behavior for agreed workload/threshold; missing runtime evidence is not PASS.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-06
- **Control:** Review composite index order, selective predicates, partial indexes, duplicate/redundant indexes and write overhead.
- **Verify:** Trace ORM/SQL and query plans; run approved query-count/plan tests at representative scales.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Evidence shows bounded query count, resource use and plan behavior for agreed workload/threshold; missing runtime evidence is not PASS.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-07
- **Control:** Inspect representative execution plans using safe read-only analysis; EXPLAIN ANALYZE executes queries, so use only approved isolated workloads.
- **Verify:** Trace ORM/SQL and query plans; run approved query-count/plan tests at representative scales.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Evidence shows bounded query count, resource use and plan behavior for agreed workload/threshold; missing runtime evidence is not PASS.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-08
- **Control:** Check long-running queries, expensive aggregates, correlated subqueries, full scans and sort spill risks.
- **Verify:** Trace ORM/SQL and query plans; run approved query-count/plan tests at representative scales.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Evidence shows bounded query count, resource use and plan behavior for agreed workload/threshold; missing runtime evidence is not PASS.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-09
- **Control:** Review offset vs cursor/keyset pagination, stable ordering and consistency.
- **Verify:** Trace ORM/SQL and query plans; run approved query-count/plan tests at representative scales.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Evidence shows bounded query count, resource use and plan behavior for agreed workload/threshold; missing runtime evidence is not PASS.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-10
- **Control:** Assess bulk insert/update/delete approaches, unnecessary per-row commits and batch size.
- **Verify:** Trace ORM/SQL and query plans; run approved query-count/plan tests at representative scales.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Evidence shows bounded query count, resource use and plan behavior for agreed workload/threshold; missing runtime evidence is not PASS.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-11
- **Control:** Check connection-pool sizing, lifecycle, timeouts and contention across web/worker instances.
- **Verify:** Trace ORM/SQL and query plans; run approved query-count/plan tests at representative scales.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Evidence shows bounded query count, resource use and plan behavior for agreed workload/threshold; missing runtime evidence is not PASS.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-12
- **Control:** Review PostgreSQL statistics, autovacuum, bloat, lock waits and slow-query observations if approved telemetry exists.
- **Verify:** Trace ORM/SQL and query plans; run approved query-count/plan tests at representative scales.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Evidence shows bounded query count, resource use and plan behavior for agreed workload/threshold; missing runtime evidence is not PASS.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-13
- **Control:** Query count budgets include pagination count queries separately from item retrieval.
- **Verify:** Capture trace for increasing fixtures; identify count versus repeated per-item queries.
- **Acceptance:** Query count budgets include pagination count queries separately from item retrieval.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-14
- **Control:** Serializer method fields do not trigger hidden per-object aggregate or permission queries.
- **Verify:** Trace serializer methods and assert query count by list size.
- **Acceptance:** Serializer method fields do not trigger hidden per-object aggregate or permission queries.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-15
- **Control:** Nested prefetch does not multiply objects into unbounded memory at high graph cardinality.
- **Verify:** Profile bounded representative fixtures and compare memory/query size.
- **Acceptance:** Nested prefetch does not multiply objects into unbounded memory at high graph cardinality.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-16
- **Control:** Repeated identical reads within one request are consolidated when correctness allows.
- **Verify:** Group sanitized SQL fingerprints and inspect redundant call paths.
- **Acceptance:** Repeated identical reads within one request are consolidated when correctness allows.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-17
- **Control:** Filtered prefetch results are reused correctly rather than causing later relation queries.
- **Verify:** Inspect relation access and query trace.
- **Acceptance:** Filtered prefetch results are reused correctly rather than causing later relation queries.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-18
- **Control:** ORM existence checks do not materialize full rows or lists unnecessarily.
- **Verify:** Inspect read path and appropriate query plan.
- **Acceptance:** ORM existence checks do not materialize full rows or lists unnecessarily.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-19
- **Control:** Popular queries are examined under realistic tenant cardinality/skew rather than tiny uniform test data.
- **Verify:** Compare safe plans on representative approved synthetic data.
- **Acceptance:** Popular queries are examined under realistic tenant cardinality/skew rather than tiny uniform test data.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-20
- **Control:** Large exports use bounded cursor/chunk processing with connection lifetime control.
- **Verify:** Inspect export iterator and profile isolated dataset.
- **Acceptance:** Large exports use bounded cursor/chunk processing with connection lifetime control.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-21
- **Control:** Database query timeouts are consistent with upstream request budgets.
- **Verify:** Compare app, pool and DB settings.
- **Acceptance:** Database query timeouts are consistent with upstream request budgets.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SQL-22
- **Control:** Per-request DB statements do not outlive cancellation and exhaust pool capacity.
- **Verify:** Review cancellation propagation and safe local test.
- **Acceptance:** Per-request DB statements do not outlive cancellation and exhaust pool capacity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
