# WEB — Frontend and browser application security/quality

Owner prompt: frontend. References: ASVS, WSTG, WCAG, NEXT (thematic).

**Domain evidence gate:** Web controls hold across supported browsers/accounts; accessibility and performance requirements are measured separately.

### WEB-01
- **Control:** Review SSR/CSR boundaries, trusted server/client configuration and exposure of server-only secrets.
- **Verify:** Trace browser/server trust boundary and data/cache/rendering; approved browser tests and profiling.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Web controls hold across supported browsers/accounts; accessibility and performance requirements are measured separately.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-02
- **Control:** Assess React/Next.js data fetching, server actions and route handlers for explicit auth checks.
- **Verify:** Trace browser/server trust boundary and data/cache/rendering; approved browser tests and profiling.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Web controls hold across supported browsers/accounts; accessibility and performance requirements are measured separately.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-03
- **Control:** Check hydration, navigation, caching and rendering cannot expose another user's data.
- **Verify:** Trace browser/server trust boundary and data/cache/rendering; approved browser tests and profiling.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Web controls hold across supported browsers/accounts; accessibility and performance requirements are measured separately.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-04
- **Control:** Review HTML injection, unsafe DOM sinks, sanitization and third-party component trust.
- **Verify:** Trace browser/server trust boundary and data/cache/rendering; approved browser tests and profiling.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Web controls hold across supported browsers/accounts; accessibility and performance requirements are measured separately.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-05
- **Control:** Check CSP and security-related browser headers according to application requirements.
- **Verify:** Trace browser/server trust boundary and data/cache/rendering; approved browser tests and profiling.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Web controls hold across supported browsers/accounts; accessibility and performance requirements are measured separately.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-06
- **Control:** Review CSRF/session handling, cross-origin requests, browser storage and token exposure.
- **Verify:** Trace browser/server trust boundary and data/cache/rendering; approved browser tests and profiling.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Web controls hold across supported browsers/accounts; accessibility and performance requirements are measured separately.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-07
- **Control:** Verify client-side validation is backed by server-side rules and authorization.
- **Verify:** Trace browser/server trust boundary and data/cache/rendering; approved browser tests and profiling.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Web controls hold across supported browsers/accounts; accessibility and performance requirements are measured separately.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-08
- **Control:** Check stale requests, race conditions, cleanup of effects, observers and event listeners.
- **Verify:** Trace browser/server trust boundary and data/cache/rendering; approved browser tests and profiling.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Web controls hold across supported browsers/accounts; accessibility and performance requirements are measured separately.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-09
- **Control:** Assess bundle size, code splitting, lazy loading, images and network waterfalls.
- **Verify:** Trace browser/server trust boundary and data/cache/rendering; approved browser tests and profiling.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Web controls hold across supported browsers/accounts; accessibility and performance requirements are measured separately.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-10
- **Control:** Review loading, error, empty, offline and permission-denied UI states.
- **Verify:** Trace browser/server trust boundary and data/cache/rendering; approved browser tests and profiling.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Web controls hold across supported browsers/accounts; accessibility and performance requirements are measured separately.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-11
- **Control:** Check accessibility against applicable WCAG guidance, keyboard use and screen reader behavior.
- **Verify:** Trace browser/server trust boundary and data/cache/rendering; approved browser tests and profiling.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Web controls hold across supported browsers/accounts; accessibility and performance requirements are measured separately.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-12
- **Control:** Verify user-visible critical calculations and UI states match authoritative backend state.
- **Verify:** Trace browser/server trust boundary and data/cache/rendering; approved browser tests and profiling.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Web controls hold across supported browsers/accounts; accessibility and performance requirements are measured separately.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-13
- **Control:** User-specific server-rendered HTML is not stored in a public CDN cache.
- **Verify:** Review rendering/cache config and two synthetic identities.
- **Acceptance:** User-specific server-rendered HTML is not stored in a public CDN cache.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-14
- **Control:** Route prefetch does not expose protected data before authorization.
- **Verify:** Inspect prefetch/server action policies and local role fixtures.
- **Acceptance:** Route prefetch does not expose protected data before authorization.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-15
- **Control:** Client bundle and source maps contain no server-only environment values.
- **Verify:** Inspect approved production-like artifact via redacted scanning.
- **Acceptance:** Client bundle and source maps contain no server-only environment values.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-16
- **Control:** Untrusted URL query state cannot create arbitrary navigation or unsafe DOM attributes.
- **Verify:** Trace routing and safe synthetic input cases.
- **Acceptance:** Untrusted URL query state cannot create arbitrary navigation or unsafe DOM attributes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-17
- **Control:** Long-lived client queries are partitioned by user and cleared at logout.
- **Verify:** Review query cache keys/invalidation and account-switch test.
- **Acceptance:** Long-lived client queries are partitioned by user and cleared at logout.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-18
- **Control:** Hydration mismatch does not expose stale private data from previous navigation.
- **Verify:** Review initial state and local browser transition.
- **Acceptance:** Hydration mismatch does not expose stale private data from previous navigation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-19
- **Control:** Payment confirmation UI derives status from backend reconciliation, not optimistic client-only success.
- **Verify:** Inspect success-state source and fake provider failure test.
- **Acceptance:** Payment confirmation UI derives status from backend reconciliation, not optimistic client-only success.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### WEB-20
- **Control:** UI prevents duplicate in-flight submissions while server independently enforces idempotency.
- **Verify:** Review state/disable handling and duplicate integration fixture.
- **Acceptance:** UI prevents duplicate in-flight submissions while server independently enforces idempotency.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
