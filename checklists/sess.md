# SESS — Sessions, token handling and cryptography

Owner prompt: security. References: ASVS, WSTG (thematic).

**Domain evidence gate:** Session or crypto requirements are enforced under relevant valid/invalid/expired/revoked scenarios.

### SESS-01
- **Control:** Check server-side JWT signature verification, allowed algorithms, issuer, audience, expiry and key rotation.
- **Verify:** Inspect token/cookie/key configuration, lifecycle and server validation; approved synthetic session tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Session or crypto requirements are enforced under relevant valid/invalid/expired/revoked scenarios.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-02
- **Control:** Verify refresh-token rotation, reuse handling, logout/revocation, expiry and device/session limits.
- **Verify:** Inspect token/cookie/key configuration, lifecycle and server validation; approved synthetic session tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Session or crypto requirements are enforced under relevant valid/invalid/expired/revoked scenarios.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-03
- **Control:** Ensure session identifiers rotate at login and privilege changes; review fixation defenses.
- **Verify:** Inspect token/cookie/key configuration, lifecycle and server validation; approved synthetic session tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Session or crypto requirements are enforced under relevant valid/invalid/expired/revoked scenarios.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-04
- **Control:** Review session cookie Secure, HttpOnly, SameSite, path and domain configuration in each environment.
- **Verify:** Inspect token/cookie/key configuration, lifecycle and server validation; approved synthetic session tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Session or crypto requirements are enforced under relevant valid/invalid/expired/revoked scenarios.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-05
- **Control:** Check sensitive operations require an appropriate valid session; reject missing, stale and invalid tokens.
- **Verify:** Inspect token/cookie/key configuration, lifecycle and server validation; approved synthetic session tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Session or crypto requirements are enforced under relevant valid/invalid/expired/revoked scenarios.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-06
- **Control:** Verify tokens are not passed via unsafe URLs, logs, analytics, crash reports, referrers or persistent plaintext storage.
- **Verify:** Inspect token/cookie/key configuration, lifecycle and server validation; approved synthetic session tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Session or crypto requirements are enforced under relevant valid/invalid/expired/revoked scenarios.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-07
- **Control:** Assess logout/account revocation propagation across caches, sockets, mobile clients and microservices.
- **Verify:** Inspect token/cookie/key configuration, lifecycle and server validation; approved synthetic session tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Session or crypto requirements are enforced under relevant valid/invalid/expired/revoked scenarios.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-08
- **Control:** Verify TLS configuration and certificate/hostname validation for client-to-server and internal integrations.
- **Verify:** Inspect token/cookie/key configuration, lifecycle and server validation; approved synthetic session tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Session or crypto requirements are enforced under relevant valid/invalid/expired/revoked scenarios.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-09
- **Control:** Review encryption at rest for sensitive data, backups and local app storage according to classification.
- **Verify:** Inspect token/cookie/key configuration, lifecycle and server validation; approved synthetic session tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Session or crypto requirements are enforced under relevant valid/invalid/expired/revoked scenarios.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-10
- **Control:** Verify approved cryptographic primitives and secure random generation; flag custom crypto and insecure defaults.
- **Verify:** Inspect token/cookie/key configuration, lifecycle and server validation; approved synthetic session tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Session or crypto requirements are enforced under relevant valid/invalid/expired/revoked scenarios.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-11
- **Control:** Evaluate key management, separation, rotation, access controls and planned compromise response.
- **Verify:** Inspect token/cookie/key configuration, lifecycle and server validation; approved synthetic session tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Session or crypto requirements are enforced under relevant valid/invalid/expired/revoked scenarios.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-12
- **Control:** Check signatures/MACs validate relevant context and use safe verification; avoid exposing verification details to users.
- **Verify:** Inspect token/cookie/key configuration, lifecycle and server validation; approved synthetic session tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Session or crypto requirements are enforced under relevant valid/invalid/expired/revoked scenarios.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-13
- **Control:** Signing keys have unique identifiers and old keys remain valid only during the approved migration/rotation interval.
- **Verify:** Review key selection, cache refresh and rotation tests.
- **Acceptance:** Signing keys have unique identifiers and old keys remain valid only during the approved migration/rotation interval.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-14
- **Control:** Invalid tokens do not cause uncontrolled remote key discovery from token-provided URLs.
- **Verify:** Inspect key retrieval trust policy and verify unknown key IDs fail safely.
- **Acceptance:** Invalid tokens do not cause uncontrolled remote key discovery from token-provided URLs.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-15
- **Control:** Session invalidation propagates after password change according to documented policy.
- **Verify:** Inspect revocation strategy and prove expected behavior with two synthetic sessions.
- **Acceptance:** Session invalidation propagates after password change according to documented policy.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-16
- **Control:** An authenticated browser response is not reused by a shared cache when it contains identity-specific data.
- **Verify:** Inspect cache-control and vary rules; test two local clients.
- **Acceptance:** An authenticated browser response is not reused by a shared cache when it contains identity-specific data.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-17
- **Control:** Long-running authenticated streams periodically re-evaluate authorization or have a bounded lifetime.
- **Verify:** Review connection lifecycle and revocation event handling.
- **Acceptance:** Long-running authenticated streams periodically re-evaluate authorization or have a bounded lifetime.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-18
- **Control:** Cookie prefixes and domain scoping restrict accidental cross-subdomain interference where supported.
- **Verify:** Review response cookie attributes and domain topology.
- **Acceptance:** Cookie prefixes and domain scoping restrict accidental cross-subdomain interference where supported.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-19
- **Control:** Cryptographic nonces/IVs meet algorithm-specific uniqueness requirements.
- **Verify:** Inspect encryption library API and nonce creation; do not dump key material.
- **Acceptance:** Cryptographic nonces/IVs meet algorithm-specific uniqueness requirements.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SESS-20
- **Control:** Time skew policy validates not-before and expiry without an excessive acceptance window.
- **Verify:** Review validation margins and synthetic clock tests.
- **Acceptance:** Time skew policy validates not-before and expiry without an excessive acceptance window.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
