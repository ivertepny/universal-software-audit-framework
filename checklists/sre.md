# SRE — Reliability, resilience and failure handling

Owner prompt: reliability. References: AWS-WA, SRE (thematic).

**Domain evidence gate:** Specified reliability and recovery behavior meets measurable objectives with preserved data integrity.

### SRE-01
- **Control:** Review explicit request, connect, read and total-operation timeouts across service boundaries.
- **Verify:** Inspect dependency policies, timeouts, SLOs and runbooks; approved isolation/failure/recovery exercises.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Specified reliability and recovery behavior meets measurable objectives with preserved data integrity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-02
- **Control:** Check retry eligibility, retry budgets, backoff/jitter and propagation of cancellation.
- **Verify:** Inspect dependency policies, timeouts, SLOs and runbooks; approved isolation/failure/recovery exercises.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Specified reliability and recovery behavior meets measurable objectives with preserved data integrity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-03
- **Control:** Assess circuit breakers, bulkheads, fallbacks and graceful degradation with consistency safeguards.
- **Verify:** Inspect dependency policies, timeouts, SLOs and runbooks; approved isolation/failure/recovery exercises.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Specified reliability and recovery behavior meets measurable objectives with preserved data integrity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-04
- **Control:** Review graceful shutdown, readiness/liveness/startup probes and draining of in-flight work.
- **Verify:** Inspect dependency policies, timeouts, SLOs and runbooks; approved isolation/failure/recovery exercises.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Specified reliability and recovery behavior meets measurable objectives with preserved data integrity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-05
- **Control:** Check restart/recovery behavior, state reconciliation and handling of partial writes.
- **Verify:** Inspect dependency policies, timeouts, SLOs and runbooks; approved isolation/failure/recovery exercises.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Specified reliability and recovery behavior meets measurable objectives with preserved data integrity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-06
- **Control:** Review dependency unavailable, slow, malformed response, throttled and quota-exceeded scenarios.
- **Verify:** Inspect dependency policies, timeouts, SLOs and runbooks; approved isolation/failure/recovery exercises.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Specified reliability and recovery behavior meets measurable objectives with preserved data integrity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-07
- **Control:** Assess redundancy, zone/region assumptions and single points of failure.
- **Verify:** Inspect dependency policies, timeouts, SLOs and runbooks; approved isolation/failure/recovery exercises.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Specified reliability and recovery behavior meets measurable objectives with preserved data integrity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-08
- **Control:** Verify failure isolation between tenants, services, queues and critical workflows.
- **Verify:** Inspect dependency policies, timeouts, SLOs and runbooks; approved isolation/failure/recovery exercises.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Specified reliability and recovery behavior meets measurable objectives with preserved data integrity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-09
- **Control:** Review readiness for schema/config/version mismatch and rolling deployments.
- **Verify:** Inspect dependency policies, timeouts, SLOs and runbooks; approved isolation/failure/recovery exercises.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Specified reliability and recovery behavior meets measurable objectives with preserved data integrity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-10
- **Control:** Check error classification and meaningful user-safe failure responses.
- **Verify:** Inspect dependency policies, timeouts, SLOs and runbooks; approved isolation/failure/recovery exercises.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Specified reliability and recovery behavior meets measurable objectives with preserved data integrity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-11
- **Control:** Define SLIs/SLOs, error budgets and operational escalation thresholds.
- **Verify:** Inspect dependency policies, timeouts, SLOs and runbooks; approved isolation/failure/recovery exercises.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Specified reliability and recovery behavior meets measurable objectives with preserved data integrity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-12
- **Control:** Design bounded, separately approved fault injection and recovery tests; record observed outcomes.
- **Verify:** Inspect dependency policies, timeouts, SLOs and runbooks; approved isolation/failure/recovery exercises.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Specified reliability and recovery behavior meets measurable objectives with preserved data integrity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-13
- **Control:** Retry budgets are not multiplied unintentionally by nested client/service retries.
- **Verify:** Calculate worst-case total attempts and compare time budget.
- **Acceptance:** Retry budgets are not multiplied unintentionally by nested client/service retries.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-14
- **Control:** Critical operation fallback does not silently report successful writes that were never committed.
- **Verify:** Inspect error mapping and local failed persistence.
- **Acceptance:** Critical operation fallback does not silently report successful writes that were never committed.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-15
- **Control:** Client cancellation propagates to downstream work except explicitly durable jobs.
- **Verify:** Review context propagation and cancellation tests.
- **Acceptance:** Client cancellation propagates to downstream work except explicitly durable jobs.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-16
- **Control:** Health probes avoid overloading a failing dependency while remaining meaningful.
- **Verify:** Inspect probe schedule, timeouts and dependencies.
- **Acceptance:** Health probes avoid overloading a failing dependency while remaining meaningful.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-17
- **Control:** Overload shedding prioritizes critical traffic and preserves tenant fairness.
- **Verify:** Review queue/rate limiter policy and approved workload design.
- **Acceptance:** Overload shedding prioritizes critical traffic and preserves tenant fairness.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-18
- **Control:** Dependency credential rotation can happen without uncontrolled outage.
- **Verify:** Review connection refresh and rotation runbook.
- **Acceptance:** Dependency credential rotation can happen without uncontrolled outage.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-19
- **Control:** API backward compatibility supports clients that cannot update immediately (especially mobile).
- **Verify:** Review contract evolution and old-version fixtures.
- **Acceptance:** API backward compatibility supports clients that cannot update immediately (especially mobile).
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SRE-20
- **Control:** Feature flag rollback preserves schema and data compatibility.
- **Verify:** Review flag transitions and rollback acceptance criteria.
- **Acceptance:** Feature flag rollback preserves schema and data compatibility.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
