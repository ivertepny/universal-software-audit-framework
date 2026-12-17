# CACHE — Caching, Redis and session stores

Owner prompt: backend. References: REDIS, SRE (thematic).

**Domain evidence gate:** Cache behaviors preserve agreed correctness, isolation and resource budgets across expiry and failure.

### CACHE-01
- **Control:** Review cache key scoping to tenant/user/role/locale and permission-sensitive variants.
- **Verify:** Inspect key namespaces, TTL, invalidation, locks, memory and failure paths; approved isolated fixture tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Cache behaviors preserve agreed correctness, isolation and resource budgets across expiry and failure.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CACHE-02
- **Control:** Evaluate TTLs, invalidation and stale-data policy for critical records.
- **Verify:** Inspect key namespaces, TTL, invalidation, locks, memory and failure paths; approved isolated fixture tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Cache behaviors preserve agreed correctness, isolation and resource budgets across expiry and failure.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CACHE-03
- **Control:** Check stale authorization or entitlement data cannot extend revoked privileges.
- **Verify:** Inspect key namespaces, TTL, invalidation, locks, memory and failure paths; approved isolated fixture tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Cache behaviors preserve agreed correctness, isolation and resource budgets across expiry and failure.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CACHE-04
- **Control:** Review cache stampedes, hot keys, thundering herd and fallback behavior.
- **Verify:** Inspect key namespaces, TTL, invalidation, locks, memory and failure paths; approved isolated fixture tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Cache behaviors preserve agreed correctness, isolation and resource budgets across expiry and failure.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CACHE-05
- **Control:** Assess Redis memory bounds, eviction policy and persistence requirements.
- **Verify:** Inspect key namespaces, TTL, invalidation, locks, memory and failure paths; approved isolated fixture tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Cache behaviors preserve agreed correctness, isolation and resource budgets across expiry and failure.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CACHE-06
- **Control:** Check connection pool, socket timeouts and cleanup across workers.
- **Verify:** Inspect key namespaces, TTL, invalidation, locks, memory and failure paths; approved isolated fixture tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Cache behaviors preserve agreed correctness, isolation and resource budgets across expiry and failure.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CACHE-07
- **Control:** Verify distributed lock ownership, expiry and release semantics; avoid relying on weak locks for financial integrity.
- **Verify:** Inspect key namespaces, TTL, invalidation, locks, memory and failure paths; approved isolated fixture tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Cache behaviors preserve agreed correctness, isolation and resource budgets across expiry and failure.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CACHE-08
- **Control:** Ensure cached sensitive data is minimized, protected and not stored indefinitely.
- **Verify:** Inspect key namespaces, TTL, invalidation, locks, memory and failure paths; approved isolated fixture tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Cache behaviors preserve agreed correctness, isolation and resource budgets across expiry and failure.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CACHE-09
- **Control:** Check serialization safety, versioning and backward compatibility.
- **Verify:** Inspect key namespaces, TTL, invalidation, locks, memory and failure paths; approved isolated fixture tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Cache behaviors preserve agreed correctness, isolation and resource budgets across expiry and failure.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CACHE-10
- **Control:** Review behavior during cache unavailability, failover or cold start; preserve correctness.
- **Verify:** Inspect key namespaces, TTL, invalidation, locks, memory and failure paths; approved isolated fixture tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Cache behaviors preserve agreed correctness, isolation and resource budgets across expiry and failure.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CACHE-11
- **Control:** Cache keys include relevant policy version where authorization depends on mutable policy.
- **Verify:** Inspect key composition and revocation fixtures.
- **Acceptance:** Cache keys include relevant policy version where authorization depends on mutable policy.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CACHE-12
- **Control:** Negative cache entries expire appropriately after resource creation.
- **Verify:** Test create following a synthetic negative lookup.
- **Acceptance:** Negative cache entries expire appropriately after resource creation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CACHE-13
- **Control:** Cache invalidation is emitted only after authoritative transaction commit.
- **Verify:** Trace commit hooks and rollback test.
- **Acceptance:** Cache invalidation is emitted only after authoritative transaction commit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CACHE-14
- **Control:** Serialization compatibility supports old/new worker builds during rolling deploy.
- **Verify:** Compare encoders and decode version fixtures.
- **Acceptance:** Serialization compatibility supports old/new worker builds during rolling deploy.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CACHE-15
- **Control:** Distributed locks use fencing or authoritative constraints where stale holders threaten integrity.
- **Verify:** Inspect write validation and failure policy.
- **Acceptance:** Distributed locks use fencing or authoritative constraints where stale holders threaten integrity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CACHE-16
- **Control:** Sensitive cache key names avoid plaintext PII and are controlled in telemetry.
- **Verify:** Inspect key construction and sanitized logs.
- **Acceptance:** Sensitive cache key names avoid plaintext PII and are controlled in telemetry.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
