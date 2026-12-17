# AUTH — Identity, authentication and account lifecycle

Owner prompt: security. References: ASVS, WSTG, API10 (thematic).

**Domain evidence gate:** Authentication and lifecycle rules hold on all relevant paths, including failure/recovery and privilege changes.

### AUTH-01
- **Control:** Verify sign-up, sign-in, email verification, password recovery, account change and deletion behavior across all supported channels.
- **Verify:** Trace identity paths and identity provider configuration; approved synthetic positive/negative identity tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Authentication and lifecycle rules hold on all relevant paths, including failure/recovery and privilege changes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-02
- **Control:** Assess password storage using vetted adaptive password hashing and appropriate parameters; never extract hashes or secrets.
- **Verify:** Trace identity paths and identity provider configuration; approved synthetic positive/negative identity tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Authentication and lifecycle rules hold on all relevant paths, including failure/recovery and privilege changes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-03
- **Control:** Verify account enumeration resistance in response bodies, status codes and timing where runtime tests are approved.
- **Verify:** Trace identity paths and identity provider configuration; approved synthetic positive/negative identity tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Authentication and lifecycle rules hold on all relevant paths, including failure/recovery and privilege changes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-04
- **Control:** Check MFA enrollment, verification, step-up, replacement and recovery, especially for admin and financial actions.
- **Verify:** Trace identity paths and identity provider configuration; approved synthetic positive/negative identity tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Authentication and lifecycle rules hold on all relevant paths, including failure/recovery and privilege changes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-05
- **Control:** Review password-reset token entropy, lifetime, binding, single-use behavior, invalidation and logging exposure.
- **Verify:** Trace identity paths and identity provider configuration; approved synthetic positive/negative identity tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Authentication and lifecycle rules hold on all relevant paths, including failure/recovery and privilege changes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-06
- **Control:** Verify brute-force and credential-stuffing defenses with bounded local tests and policy review.
- **Verify:** Trace identity paths and identity provider configuration; approved synthetic positive/negative identity tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Authentication and lifecycle rules hold on all relevant paths, including failure/recovery and privilege changes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-07
- **Control:** Check login/registration rate limiting balances abuse prevention against account lockout denial of service.
- **Verify:** Trace identity paths and identity provider configuration; approved synthetic positive/negative identity tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Authentication and lifecycle rules hold on all relevant paths, including failure/recovery and privilege changes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-08
- **Control:** Verify OAuth/OIDC issuer, audience, redirect validation, state, nonce and PKCE as applicable.
- **Verify:** Trace identity paths and identity provider configuration; approved synthetic positive/negative identity tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Authentication and lifecycle rules hold on all relevant paths, including failure/recovery and privilege changes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-09
- **Control:** Review identity linking, SSO provisioning/deprovisioning and email/phone changes for takeover risk.
- **Verify:** Trace identity paths and identity provider configuration; approved synthetic positive/negative identity tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Authentication and lifecycle rules hold on all relevant paths, including failure/recovery and privilege changes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-10
- **Control:** Verify reauthentication after sensitive account changes and high-risk operations.
- **Verify:** Trace identity paths and identity provider configuration; approved synthetic positive/negative identity tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Authentication and lifecycle rules hold on all relevant paths, including failure/recovery and privilege changes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-11
- **Control:** Check disabled, deleted, locked and suspended identities cannot continue accessing restricted workflows.
- **Verify:** Trace identity paths and identity provider configuration; approved synthetic positive/negative identity tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Authentication and lifecycle rules hold on all relevant paths, including failure/recovery and privilege changes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-12
- **Control:** Verify service accounts and machine credentials are narrowly scoped and distinct from end-user identities.
- **Verify:** Trace identity paths and identity provider configuration; approved synthetic positive/negative identity tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Authentication and lifecycle rules hold on all relevant paths, including failure/recovery and privilege changes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-13
- **Control:** An invitation is bound to the intended organization, recipient, role and expiry; it cannot grant an arbitrary role.
- **Verify:** Inspect invite issue/accept paths and assert expiry, recipient binding and role invariant with synthetic invitations.
- **Acceptance:** An invitation is bound to the intended organization, recipient, role and expiry; it cannot grant an arbitrary role.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-14
- **Control:** Account recovery codes are single-use, protected at rest and invalidated on regeneration.
- **Verify:** Inspect recovery-code persistence and verify a local fixture cannot redeem an already consumed code.
- **Acceptance:** Account recovery codes are single-use, protected at rest and invalidated on regeneration.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-15
- **Control:** A change of primary login identifier requires verified ownership of the new identifier and protects account recovery.
- **Verify:** Trace identifier update and notification flow; assert unverified changes are rejected.
- **Acceptance:** A change of primary login identifier requires verified ownership of the new identifier and protects account recovery.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-16
- **Control:** Federated identity is keyed by trusted issuer and stable subject, not a mutable display name or unverified email.
- **Verify:** Review identity mapping and test two synthetic issuers with colliding profile fields.
- **Acceptance:** Federated identity is keyed by trusted issuer and stable subject, not a mutable display name or unverified email.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-17
- **Control:** Account linking requires proof of control of both identities or a documented authorized administrative process.
- **Verify:** Inspect link/unlink flows and test the absence of one proof.
- **Acceptance:** Account linking requires proof of control of both identities or a documented authorized administrative process.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-18
- **Control:** Device registration for trusted sessions has an explicit lifecycle and revocation path.
- **Verify:** Trace register/revoke and check session enforcement after device removal.
- **Acceptance:** Device registration for trusted sessions has an explicit lifecycle and revocation path.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-19
- **Control:** Enrollment and recovery have a risk-appropriate rate limit independent of password login limits.
- **Verify:** Inspect limit configuration and synthetic recovery/enrollment fixtures.
- **Acceptance:** Enrollment and recovery have a risk-appropriate rate limit independent of password login limits.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AUTH-20
- **Control:** Account status changes invalidate pending recovery and invitation grants where required.
- **Verify:** Test status transition followed by a stale synthetic grant.
- **Acceptance:** Account status changes invalidate pending recovery and invitation grants where required.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
