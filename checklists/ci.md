# CI — CI/CD, release and developer workflow

Owner prompt: devsecops. References: SSDF, SLSA, TOB (thematic).

**Domain evidence gate:** Actual CI policies and workflow paths satisfy required review, isolation and artifact integrity constraints.

### CI-01
- **Control:** Review workflow definitions, triggers, untrusted PR/fork execution and runner isolation.
- **Verify:** Inspect workflow trust boundaries, permissions, gates, runner isolation and release provenance.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual CI policies and workflow paths satisfy required review, isolation and artifact integrity constraints.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CI-02
- **Control:** Check least privilege for CI tokens, deployment roles, repository permissions and artifact access.
- **Verify:** Inspect workflow trust boundaries, permissions, gates, runner isolation and release provenance.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual CI policies and workflow paths satisfy required review, isolation and artifact integrity constraints.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CI-03
- **Control:** Review third-party workflow action versions/pinning, scripts and input safety.
- **Verify:** Inspect workflow trust boundaries, permissions, gates, runner isolation and release provenance.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual CI policies and workflow paths satisfy required review, isolation and artifact integrity constraints.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CI-04
- **Control:** Ensure secrets are scoped and not exposed through logs, caches, artifacts or untrusted code.
- **Verify:** Inspect workflow trust boundaries, permissions, gates, runner isolation and release provenance.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual CI policies and workflow paths satisfy required review, isolation and artifact integrity constraints.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CI-05
- **Control:** Check branch protection, review requirements, signed release controls and separation of duties as applicable.
- **Verify:** Inspect workflow trust boundaries, permissions, gates, runner isolation and release provenance.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual CI policies and workflow paths satisfy required review, isolation and artifact integrity constraints.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CI-06
- **Control:** Review lint/type/test/security gate configurations and conditions that bypass/fail open.
- **Verify:** Inspect workflow trust boundaries, permissions, gates, runner isolation and release provenance.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual CI policies and workflow paths satisfy required review, isolation and artifact integrity constraints.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CI-07
- **Control:** Verify artifact promotion between environments uses approved immutable builds.
- **Verify:** Inspect workflow trust boundaries, permissions, gates, runner isolation and release provenance.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual CI policies and workflow paths satisfy required review, isolation and artifact integrity constraints.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CI-08
- **Control:** Review migration order, deployment health checks, rollout/rollback and feature-flag safety.
- **Verify:** Inspect workflow trust boundaries, permissions, gates, runner isolation and release provenance.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual CI policies and workflow paths satisfy required review, isolation and artifact integrity constraints.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CI-09
- **Control:** Check staging/production configuration parity where intended and credential/role separation.
- **Verify:** Inspect workflow trust boundaries, permissions, gates, runner isolation and release provenance.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual CI policies and workflow paths satisfy required review, isolation and artifact integrity constraints.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CI-10
- **Control:** Review pipeline resilience to flaky tests and failed/partial deployments.
- **Verify:** Inspect workflow trust boundaries, permissions, gates, runner isolation and release provenance.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual CI policies and workflow paths satisfy required review, isolation and artifact integrity constraints.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CI-11
- **Control:** Verify release audit trail, build metadata, approvals and incident rollback runbook.
- **Verify:** Inspect workflow trust boundaries, permissions, gates, runner isolation and release provenance.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual CI policies and workflow paths satisfy required review, isolation and artifact integrity constraints.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CI-12
- **Control:** Deployment approval applies to the actual environment/action rather than a mutable job label.
- **Verify:** Review protected environment configuration and gate flow.
- **Acceptance:** Deployment approval applies to the actual environment/action rather than a mutable job label.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CI-13
- **Control:** Untrusted workflow outputs are safely passed without shell string interpolation.
- **Verify:** Inspect expression use and script argument boundaries.
- **Acceptance:** Untrusted workflow outputs are safely passed without shell string interpolation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CI-14
- **Control:** CI caches from untrusted jobs cannot poison privileged build inputs.
- **Verify:** Review key scopes and restore rules.
- **Acceptance:** CI caches from untrusted jobs cannot poison privileged build inputs.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CI-15
- **Control:** Release automation cannot deploy an artifact from a different branch/commit than approved.
- **Verify:** Trace artifact IDs and provenance verification.
- **Acceptance:** Release automation cannot deploy an artifact from a different branch/commit than approved.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CI-16
- **Control:** Privileged deployment runners are isolated from untrusted build scripts.
- **Verify:** Review runner pools and access policy.
- **Acceptance:** Privileged deployment runners are isolated from untrusted build scripts.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
