# NODE — Node.js, NestJS and TypeScript specifics

Owner prompt: backend. References: NEST, SSDF (thematic).

**Domain evidence gate:** Applicable Node/Nest controls hold under relevant request, error and lifecycle paths.

### NODE-01
- **Control:** Review NestJS guards, decorators, global validation pipe and per-route exceptions; verify default protection.
- **Verify:** Inspect NestJS guards/DTOs, runtime I/O/async and packages; approved local framework tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Node/Nest controls hold under relevant request, error and lifecycle paths.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-02
- **Control:** Check DTO transform/whitelist behavior, nested validation and mass assignment risks.
- **Verify:** Inspect NestJS guards/DTOs, runtime I/O/async and packages; approved local framework tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Node/Nest controls hold under relevant request, error and lifecycle paths.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-03
- **Control:** Review interceptors, exception filters and middleware order, including security and tenant context.
- **Verify:** Inspect NestJS guards/DTOs, runtime I/O/async and packages; approved local framework tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Node/Nest controls hold under relevant request, error and lifecycle paths.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-04
- **Control:** Assess ORM query patterns, relation loading, connection pooling and transaction manager usage.
- **Verify:** Inspect NestJS guards/DTOs, runtime I/O/async and packages; approved local framework tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Node/Nest controls hold under relevant request, error and lifecycle paths.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-05
- **Control:** Check event loop blocking, synchronous file/crypto work, CPU-heavy parsing and worker use.
- **Verify:** Inspect NestJS guards/DTOs, runtime I/O/async and packages; approved local framework tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Node/Nest controls hold under relevant request, error and lifecycle paths.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-06
- **Control:** Review Promise lifecycle, unhandled rejections, cancellation and timeout cleanup.
- **Verify:** Inspect NestJS guards/DTOs, runtime I/O/async and packages; approved local framework tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Node/Nest controls hold under relevant request, error and lifecycle paths.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-07
- **Control:** Check event listeners, timers, subscriptions and streams for leak/backpressure issues.
- **Verify:** Inspect NestJS guards/DTOs, runtime I/O/async and packages; approved local framework tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Node/Nest controls hold under relevant request, error and lifecycle paths.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-08
- **Control:** Review prototype pollution and unsafe merge/parsing patterns; validate untrusted object properties.
- **Verify:** Inspect NestJS guards/DTOs, runtime I/O/async and packages; approved local framework tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Node/Nest controls hold under relevant request, error and lifecycle paths.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-09
- **Control:** Review dependency lockfile, npm scripts, transitive advisories and build artifact trust.
- **Verify:** Inspect NestJS guards/DTOs, runtime I/O/async and packages; approved local framework tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Node/Nest controls hold under relevant request, error and lifecycle paths.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-10
- **Control:** Check Node runtime flags/configuration, heap limits, graceful shutdown, clustering and health probes.
- **Verify:** Inspect NestJS guards/DTOs, runtime I/O/async and packages; approved local framework tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Node/Nest controls hold under relevant request, error and lifecycle paths.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-11
- **Control:** Review SSR and serverless behavior when using Next.js/NestJS adapters; avoid shared request state.
- **Verify:** Inspect NestJS guards/DTOs, runtime I/O/async and packages; approved local framework tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Node/Nest controls hold under relevant request, error and lifecycle paths.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-12
- **Control:** Verify TypeScript strictness and runtime validation where compile-time types offer no guarantee.
- **Verify:** Inspect NestJS guards/DTOs, runtime I/O/async and packages; approved local framework tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Node/Nest controls hold under relevant request, error and lifecycle paths.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-13
- **Control:** NestJS request-scoped providers do not retain request context in singleton instances.
- **Verify:** Inspect DI lifetimes and request ownership.
- **Acceptance:** NestJS request-scoped providers do not retain request context in singleton instances.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-14
- **Control:** TypeORM/Prisma transaction callback uses transaction-scoped client in nested calls.
- **Verify:** Trace repository calls and rollback fixture.
- **Acceptance:** TypeORM/Prisma transaction callback uses transaction-scoped client in nested calls.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-15
- **Control:** NestJS DTOs explicitly handle optional versus null fields according to patch semantics.
- **Verify:** Compare validation transforms and synthetic update.
- **Acceptance:** NestJS DTOs explicitly handle optional versus null fields according to patch semantics.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-16
- **Control:** Node streams apply pipeline error/close handling and cancellation.
- **Verify:** Inspect stream lifetime and safe local failure test.
- **Acceptance:** Node streams apply pipeline error/close handling and cancellation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### NODE-17
- **Control:** Node HTTP client agents apply bounded sockets and timeouts.
- **Verify:** Review client pool options and downstream budgets.
- **Acceptance:** Node HTTP client agents apply bounded sockets and timeouts.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
