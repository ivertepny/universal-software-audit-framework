# API — REST, GraphQL, WebSockets and integrations

Owner prompt: backend. References: API10, ASVS, WSTG (thematic).

**Domain evidence gate:** Every applicable operation enforces its contract, access controls and defined resource limits.

### API-01
- **Control:** Reconcile documented API schema with actual routes, methods, input and response models.
- **Verify:** Compare route/operation contracts with actual handlers, validation and tests; inspect errors and resource policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Every applicable operation enforces its contract, access controls and defined resource limits.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-02
- **Control:** Verify schema validation and consistent rejection of missing, extra, malformed and oversized fields.
- **Verify:** Compare route/operation contracts with actual handlers, validation and tests; inspect errors and resource policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Every applicable operation enforces its contract, access controls and defined resource limits.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-03
- **Control:** Review per-operation rate limits, concurrency controls, request size/time budgets and bounded pagination.
- **Verify:** Compare route/operation contracts with actual handlers, validation and tests; inspect errors and resource policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Every applicable operation enforces its contract, access controls and defined resource limits.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-04
- **Control:** Verify allowlisted sorting/filtering fields, safe defaults, bounded export and search operations.
- **Verify:** Compare route/operation contracts with actual handlers, validation and tests; inspect errors and resource policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Every applicable operation enforces its contract, access controls and defined resource limits.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-05
- **Control:** Check API version lifecycle, backward compatibility, deprecated endpoints and documentation exposure.
- **Verify:** Compare route/operation contracts with actual handlers, validation and tests; inspect errors and resource policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Every applicable operation enforces its contract, access controls and defined resource limits.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-06
- **Control:** Review CORS, CSRF, cookie-based API authentication and origin policies.
- **Verify:** Compare route/operation contracts with actual handlers, validation and tests; inspect errors and resource policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Every applicable operation enforces its contract, access controls and defined resource limits.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-07
- **Control:** Check reverse proxy trust, forwarding headers, host validation and consistency of HTTP parsing across layers.
- **Verify:** Compare route/operation contracts with actual handlers, validation and tests; inspect errors and resource policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Every applicable operation enforces its contract, access controls and defined resource limits.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-08
- **Control:** Review GraphQL operation complexity, depth, pagination, batching, resolver auth and schema exposure policy.
- **Verify:** Compare route/operation contracts with actual handlers, validation and tests; inspect errors and resource policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Every applicable operation enforces its contract, access controls and defined resource limits.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-09
- **Control:** Verify socket handshake, per-message authorization, reconnect semantics and disconnect cleanup.
- **Verify:** Compare route/operation contracts with actual handlers, validation and tests; inspect errors and resource policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Every applicable operation enforces its contract, access controls and defined resource limits.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-10
- **Control:** Check webhook authenticity, replay protection, idempotency, freshness and stable event processing.
- **Verify:** Compare route/operation contracts with actual handlers, validation and tests; inspect errors and resource policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Every applicable operation enforces its contract, access controls and defined resource limits.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-11
- **Control:** Verify third-party response validation, timeouts, failure behavior, schema drift and untrusted data handling.
- **Verify:** Compare route/operation contracts with actual handlers, validation and tests; inspect errors and resource policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Every applicable operation enforces its contract, access controls and defined resource limits.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-12
- **Control:** Check outbound API egress, response integrity, quota/cost budgets and failure isolation.
- **Verify:** Compare route/operation contracts with actual handlers, validation and tests; inspect errors and resource policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Every applicable operation enforces its contract, access controls and defined resource limits.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-13
- **Control:** All write operations have documented replay semantics, including no-body and partial-update requests.
- **Verify:** Compare OpenAPI contract to handlers and state assertions.
- **Acceptance:** All write operations have documented replay semantics, including no-body and partial-update requests.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-14
- **Control:** Error envelope is consistent across proxy, app and validation layers without disclosing internal errors.
- **Verify:** Inspect error middleware and approved local negative response captures.
- **Acceptance:** Error envelope is consistent across proxy, app and validation layers without disclosing internal errors.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-15
- **Control:** Conditional requests/ETags enforce concurrency semantics where used for updates.
- **Verify:** Test stale fixture versions and expected conflict response.
- **Acceptance:** Conditional requests/ETags enforce concurrency semantics where used for updates.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-16
- **Control:** Cache directives on API responses are appropriate for authenticated and personalized content.
- **Verify:** Compare response policies for public vs private routes.
- **Acceptance:** Cache directives on API responses are appropriate for authenticated and personalized content.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-17
- **Control:** Webhook endpoints restrict accepted event types, schema versions and intended destination context.
- **Verify:** Review dispatch table and test unsupported synthetic event.
- **Acceptance:** Webhook endpoints restrict accepted event types, schema versions and intended destination context.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-18
- **Control:** API pagination metadata and total counts respect tenant filtering.
- **Verify:** Inspect counting and list queries; compare synthetic tenant fixtures.
- **Acceptance:** API pagination metadata and total counts respect tenant filtering.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-19
- **Control:** Batch request processing has a maximum item count and total work budget.
- **Verify:** Inspect validation and boundary request tests in isolation.
- **Acceptance:** Batch request processing has a maximum item count and total work budget.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-20
- **Control:** File API returns appropriate status/headers for ranges and streaming errors without unbounded buffering.
- **Verify:** Review range handler and bounded local tests.
- **Acceptance:** File API returns appropriate status/headers for ranges and streaming errors without unbounded buffering.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-21
- **Control:** HTTP method semantics prevent unintended writes via read-only request methods.
- **Verify:** Inspect handlers, framework routing and synthetic side-effect assertions.
- **Acceptance:** HTTP method semantics prevent unintended writes via read-only request methods.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-22
- **Control:** Untrusted forwarding headers are accepted only from configured trusted proxies.
- **Verify:** Review deployment proxy chain and app trust settings.
- **Acceptance:** Untrusted forwarding headers are accepted only from configured trusted proxies.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-23
- **Control:** CORS preflight and credential policy are specifically scoped to allowed origins.
- **Verify:** Compare middleware and intended browser integrations.
- **Acceptance:** CORS preflight and credential policy are specifically scoped to allowed origins.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### API-24
- **Control:** A service's internal-only endpoints require network and/or service identity protections matching the threat model.
- **Verify:** Inspect routing and service policy; no unauthorized access attempt.
- **Acceptance:** A service's internal-only endpoints require network and/or service identity protections matching the threat model.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
