# DATA — Database schema, integrity and migrations

Owner prompt: database. References: PG, SSDF (thematic).

**Domain evidence gate:** Relevant data invariants and migration safety requirements are supported by schema/code and tests.

### DATA-01
- **Control:** Verify primary/foreign keys, unique constraints, nullability and check constraints reflect domain invariants.
- **Verify:** Inspect schemas, migration SQL, constraints and model definitions; use approved isolated DB fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant data invariants and migration safety requirements are supported by schema/code and tests.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-02
- **Control:** Review tenant ownership fields and database-level isolation where applicable.
- **Verify:** Inspect schemas, migration SQL, constraints and model definitions; use approved isolated DB fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant data invariants and migration safety requirements are supported by schema/code and tests.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-03
- **Control:** Check data type precision, overflow, length limits, timezone handling, collation and encoding.
- **Verify:** Inspect schemas, migration SQL, constraints and model definitions; use approved isolated DB fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant data invariants and migration safety requirements are supported by schema/code and tests.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-04
- **Control:** Review normalization/denormalization trade-offs and synchronization of derived data.
- **Verify:** Inspect schemas, migration SQL, constraints and model definitions; use approved isolated DB fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant data invariants and migration safety requirements are supported by schema/code and tests.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-05
- **Control:** Check cascading deletes, orphaned rows, soft delete behavior and lifecycle of related data.
- **Verify:** Inspect schemas, migration SQL, constraints and model definitions; use approved isolated DB fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant data invariants and migration safety requirements are supported by schema/code and tests.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-06
- **Control:** Verify critical uniqueness and consistency are enforced in the database, not only in application code.
- **Verify:** Inspect schemas, migration SQL, constraints and model definitions; use approved isolated DB fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant data invariants and migration safety requirements are supported by schema/code and tests.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-07
- **Control:** Assess migrations for data loss, lock duration, backfill, compatibility, batching and rollback strategy.
- **Verify:** Inspect schemas, migration SQL, constraints and model definitions; use approved isolated DB fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant data invariants and migration safety requirements are supported by schema/code and tests.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-08
- **Control:** Check migration ordering and multi-service deployment compatibility, including mixed app versions.
- **Verify:** Inspect schemas, migration SQL, constraints and model definitions; use approved isolated DB fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant data invariants and migration safety requirements are supported by schema/code and tests.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-09
- **Control:** Verify production schema drift detection against migrations and desired constraints.
- **Verify:** Inspect schemas, migration SQL, constraints and model definitions; use approved isolated DB fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant data invariants and migration safety requirements are supported by schema/code and tests.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-10
- **Control:** Review read replicas, lag-sensitive operations, stale reads and read-your-writes requirements.
- **Verify:** Inspect schemas, migration SQL, constraints and model definitions; use approved isolated DB fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant data invariants and migration safety requirements are supported by schema/code and tests.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-11
- **Control:** Check backup coverage and restore validation for databases and related storage.
- **Verify:** Inspect schemas, migration SQL, constraints and model definitions; use approved isolated DB fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant data invariants and migration safety requirements are supported by schema/code and tests.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-12
- **Control:** Assess partitioning/table growth, archival and lifecycle requirements.
- **Verify:** Inspect schemas, migration SQL, constraints and model definitions; use approved isolated DB fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant data invariants and migration safety requirements are supported by schema/code and tests.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-13
- **Control:** Database uniqueness rules account for case folding/normalization where identities are equivalent.
- **Verify:** Review indexes/collation and duplicate synthetic identity fixture.
- **Acceptance:** Database uniqueness rules account for case folding/normalization where identities are equivalent.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-14
- **Control:** Nullable columns do not unintentionally bypass uniqueness/business invariants.
- **Verify:** Inspect null semantics and test constraint boundaries.
- **Acceptance:** Nullable columns do not unintentionally bypass uniqueness/business invariants.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-15
- **Control:** Soft-deleted rows are excluded consistently from unique checks, access and new record creation as intended.
- **Verify:** Review managers and constraints with synthetic lifecycle fixtures.
- **Acceptance:** Soft-deleted rows are excluded consistently from unique checks, access and new record creation as intended.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-16
- **Control:** Temporal intervals enforce start/end order and non-overlap when required.
- **Verify:** Inspect constraints and boundary time fixtures.
- **Acceptance:** Temporal intervals enforce start/end order and non-overlap when required.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-17
- **Control:** Append-only ledger/event tables define correction rather than silent mutation.
- **Verify:** Review write roles and adjustment path.
- **Acceptance:** Append-only ledger/event tables define correction rather than silent mutation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-18
- **Control:** Schema changes that introduce required columns support mixed-version deployments.
- **Verify:** Review migration/default/backfill and compatibility plan.
- **Acceptance:** Schema changes that introduce required columns support mixed-version deployments.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-19
- **Control:** Database functions/triggers have a known execution privilege and search-path policy.
- **Verify:** Inspect DDL and deployment role configuration.
- **Acceptance:** Database functions/triggers have a known execution privilege and search-path policy.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DATA-20
- **Control:** Application field defaults and database defaults agree on critical semantics.
- **Verify:** Compare models/migrations and test omitted value.
- **Acceptance:** Application field defaults and database defaults agree on critical semantics.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
