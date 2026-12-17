# QA — Testing strategy, correctness and quality gates

Owner prompt: qa. References: SSDF, TOB (thematic).

**Domain evidence gate:** Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.

### QA-01
- **Control:** Inventory unit, integration, contract, end-to-end, mobile/device and infrastructure tests.
- **Verify:** Inspect mapped tests, fixtures, CI assertions, negative cases and approved execution logs.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-02
- **Control:** Map tests to critical workflows, risks, invariants and control IDs rather than relying on coverage percent.
- **Verify:** Inspect mapped tests, fixtures, CI assertions, negative cases and approved execution logs.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-03
- **Control:** Review tests for meaningful assertions, negative cases, boundaries, error handling and role/tenant isolation.
- **Verify:** Inspect mapped tests, fixtures, CI assertions, negative cases and approved execution logs.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-04
- **Control:** Verify test data is synthetic, deterministic or controlled; review teardown and external-service isolation.
- **Verify:** Inspect mapped tests, fixtures, CI assertions, negative cases and approved execution logs.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-05
- **Control:** Check integration tests use realistic DB/queue/cache behavior where necessary.
- **Verify:** Inspect mapped tests, fixtures, CI assertions, negative cases and approved execution logs.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-06
- **Control:** Review property-based or generative tests for parsing, validation, serialization and domain invariants.
- **Verify:** Inspect mapped tests, fixtures, CI assertions, negative cases and approved execution logs.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-07
- **Control:** Check bounded fuzz testing proposals and safe isolated targets; record required approvals.
- **Verify:** Inspect mapped tests, fixtures, CI assertions, negative cases and approved execution logs.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-08
- **Control:** Review API contract/schema compatibility and integration behavior with external providers.
- **Verify:** Inspect mapped tests, fixtures, CI assertions, negative cases and approved execution logs.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-09
- **Control:** Assess regression tests for previously reported defects and critical incidents.
- **Verify:** Inspect mapped tests, fixtures, CI assertions, negative cases and approved execution logs.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-10
- **Control:** Review mutation test proposals where useful, flaky tests and false-positive gate behavior.
- **Verify:** Inspect mapped tests, fixtures, CI assertions, negative cases and approved execution logs.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-11
- **Control:** Design load/stress/soak scenarios with workload assumptions, budgets, assertions and stop conditions.
- **Verify:** Inspect mapped tests, fixtures, CI assertions, negative cases and approved execution logs.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-12
- **Control:** Design concurrency, failover, retry and restart tests for critical flows in isolation.
- **Verify:** Inspect mapped tests, fixtures, CI assertions, negative cases and approved execution logs.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-13
- **Control:** Verify mobile regression matrix across permissions, network conditions, lifecycle and devices.
- **Verify:** Inspect mapped tests, fixtures, CI assertions, negative cases and approved execution logs.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-14
- **Control:** Measure existing coverage only if tools and test execution are approved; record command, scope and exclusions.
- **Verify:** Inspect mapped tests, fixtures, CI assertions, negative cases and approved execution logs.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-15
- **Control:** Assess CI enforcement and missing critical tests; generate prioritized test backlog.
- **Verify:** Inspect mapped tests, fixtures, CI assertions, negative cases and approved execution logs.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Critical workflow and control acceptance assertions are effective and verified; missing coverage remains explicit.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-16
- **Control:** Tests detect a missing authorization guard rather than only testing successfully authorized users.
- **Verify:** Review negative role matrix and assertion reachability.
- **Acceptance:** Tests detect a missing authorization guard rather than only testing successfully authorized users.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-17
- **Control:** Contract tests cover backward compatibility with prior supported mobile versions.
- **Verify:** Inspect version fixtures and contract gates.
- **Acceptance:** Contract tests cover backward compatibility with prior supported mobile versions.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-18
- **Control:** Query count regression test scales item count independently of fixture setup noise.
- **Verify:** Inspect count capture around request and compare fixtures.
- **Acceptance:** Query count regression test scales item count independently of fixture setup noise.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-19
- **Control:** A time-dependent test uses controlled time rather than arbitrary sleep.
- **Verify:** Review test determinism and clock injection.
- **Acceptance:** A time-dependent test uses controlled time rather than arbitrary sleep.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-20
- **Control:** Parallel tests allocate independent tenant/data namespaces.
- **Verify:** Inspect fixtures and isolation strategy.
- **Acceptance:** Parallel tests allocate independent tenant/data namespaces.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-21
- **Control:** Failure injection asserts absence of partial business side effects, not only error status.
- **Verify:** Review test persisted-state assertions.
- **Acceptance:** Failure injection asserts absence of partial business side effects, not only error status.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-22
- **Control:** Performance test reports error rate together with latency rather than dropping failed requests.
- **Verify:** Inspect benchmark metrics and reporting.
- **Acceptance:** Performance test reports error rate together with latency rather than dropping failed requests.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### QA-23
- **Control:** API tests cover unsupported content type and oversized input without stressing live systems.
- **Verify:** Review local bounded boundary fixtures.
- **Acceptance:** API tests cover unsupported content type and oversized input without stressing live systems.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
