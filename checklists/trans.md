# TRANS — Transactions, concurrency and state

Owner prompt: concurrency. References: PG, SRE (thematic).

**Domain evidence gate:** Persisted state satisfies the invariant under specified retries, failures and concurrency.

### TRANS-01
- **Control:** Identify multi-step operations whose writes require an atomic transaction.
- **Verify:** Map invariants, transactions, locks and retry paths; use bounded local concurrent/replay tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Persisted state satisfies the invariant under specified retries, failures and concurrency.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-02
- **Control:** Review transaction boundaries, isolation level and consistency guarantees for critical workflows.
- **Verify:** Map invariants, transactions, locks and retry paths; use bounded local concurrent/replay tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Persisted state satisfies the invariant under specified retries, failures and concurrency.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-03
- **Control:** Check read-modify-write races and lost-update protection with suitable locking, constraints or optimistic concurrency.
- **Verify:** Map invariants, transactions, locks and retry paths; use bounded local concurrent/replay tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Persisted state satisfies the invariant under specified retries, failures and concurrency.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-04
- **Control:** Verify database locking order, deadlock handling, bounded retries and transaction duration.
- **Verify:** Map invariants, transactions, locks and retry paths; use bounded local concurrent/replay tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Persisted state satisfies the invariant under specified retries, failures and concurrency.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-05
- **Control:** Assess concurrent creation/update/delete, including check-then-act patterns and duplicate requests.
- **Verify:** Map invariants, transactions, locks and retry paths; use bounded local concurrent/replay tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Persisted state satisfies the invariant under specified retries, failures and concurrency.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-06
- **Control:** Verify idempotency keys are scoped, persisted, bound to intended operations and have safe retention policy.
- **Verify:** Map invariants, transactions, locks and retry paths; use bounded local concurrent/replay tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Persisted state satisfies the invariant under specified retries, failures and concurrency.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-07
- **Control:** Ensure financial/resource counters and quotas cannot be exceeded during concurrent operations.
- **Verify:** Map invariants, transactions, locks and retry paths; use bounded local concurrent/replay tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Persisted state satisfies the invariant under specified retries, failures and concurrency.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-08
- **Control:** Review commit-vs-publish ordering, outbox/inbox patterns and reconciliation of cross-service changes.
- **Verify:** Map invariants, transactions, locks and retry paths; use bounded local concurrent/replay tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Persisted state satisfies the invariant under specified retries, failures and concurrency.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-09
- **Control:** Verify timeout/retry behavior when outcome is unknown or response is lost.
- **Verify:** Map invariants, transactions, locks and retry paths; use bounded local concurrent/replay tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Persisted state satisfies the invariant under specified retries, failures and concurrency.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-10
- **Control:** Check async code thread/task safety, shared mutable state and cancellation cleanup.
- **Verify:** Map invariants, transactions, locks and retry paths; use bounded local concurrent/replay tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Persisted state satisfies the invariant under specified retries, failures and concurrency.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-11
- **Control:** Review monotonic version/timestamp assumptions and conflict handling.
- **Verify:** Map invariants, transactions, locks and retry paths; use bounded local concurrent/replay tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Persisted state satisfies the invariant under specified retries, failures and concurrency.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-12
- **Control:** Test state transitions and invariants with approved repeat/concurrent synthetic operations.
- **Verify:** Map invariants, transactions, locks and retry paths; use bounded local concurrent/replay tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Persisted state satisfies the invariant under specified retries, failures and concurrency.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-13
- **Control:** Idempotency keys distinguish authenticated principal, operation and normalized request intent.
- **Verify:** Review persistence key and local same-key/different-request fixture.
- **Acceptance:** Idempotency keys distinguish authenticated principal, operation and normalized request intent.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-14
- **Control:** A side effect is not repeated after ambiguous network completion and retry.
- **Verify:** Simulate lost response using local stub; assert one persisted effect.
- **Acceptance:** A side effect is not repeated after ambiguous network completion and retry.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-15
- **Control:** Transaction rollback cleans up pending notifications and external dispatch records.
- **Verify:** Inspect rollback paths and synthetic failure test.
- **Acceptance:** Transaction rollback cleans up pending notifications and external dispatch records.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-16
- **Control:** Optimistic version checks cannot silently succeed on stale updates.
- **Verify:** Issue concurrent local fixture updates and assert expected loser.
- **Acceptance:** Optimistic version checks cannot silently succeed on stale updates.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-17
- **Control:** Job deduplication retains keys at least for the documented replay period.
- **Verify:** Review retention and time boundary fixture.
- **Acceptance:** Job deduplication retains keys at least for the documented replay period.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-18
- **Control:** Cross-service compensation is safe to retry and itself idempotent.
- **Verify:** Review compensation state machine and duplicate synthetic event.
- **Acceptance:** Cross-service compensation is safe to retry and itself idempotent.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-19
- **Control:** Multi-row updates preserve invariants under concurrent distinct idempotency keys.
- **Verify:** Check database constraints/locking and local bounded concurrency.
- **Acceptance:** Multi-row updates preserve invariants under concurrent distinct idempotency keys.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### TRANS-20
- **Control:** Clock-dependent ordering uses logical sequence or explicit tie-breaking where necessary.
- **Verify:** Inspect order logic and equal timestamp fixtures.
- **Acceptance:** Clock-dependent ordering uses logical sequence or explicit tie-breaking where necessary.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
