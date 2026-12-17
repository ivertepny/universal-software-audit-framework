# SECRET — Secrets, configuration and sensitive data exposure

Owner prompt: security. References: ASVS, SSDF (thematic).

**Domain evidence gate:** No prohibited secret exposure or permissive fallback is evidenced; requirements for protection and lifecycle hold.

### SECRET-01
- **Control:** Inspect configuration templates and repository history where authorized for secret references; redact findings.
- **Verify:** Review redacted config, local artifacts and approved secret-scan metadata, identity/rotation policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No prohibited secret exposure or permissive fallback is evidenced; requirements for protection and lifecycle hold.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SECRET-02
- **Control:** Validate use of appropriate secret managers or protected environment injection.
- **Verify:** Review redacted config, local artifacts and approved secret-scan metadata, identity/rotation policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No prohibited secret exposure or permissive fallback is evidenced; requirements for protection and lifecycle hold.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SECRET-03
- **Control:** Check dev defaults, debug flags and sample credentials cannot be enabled accidentally in production.
- **Verify:** Review redacted config, local artifacts and approved secret-scan metadata, identity/rotation policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No prohibited secret exposure or permissive fallback is evidenced; requirements for protection and lifecycle hold.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SECRET-04
- **Control:** Verify secret exposure prevention in logs, screenshots, telemetry, build args, client bundles and mobile artifacts.
- **Verify:** Review redacted config, local artifacts and approved secret-scan metadata, identity/rotation policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No prohibited secret exposure or permissive fallback is evidenced; requirements for protection and lifecycle hold.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SECRET-05
- **Control:** Review privileges, expiry, rotation and ownership of service/API credentials.
- **Verify:** Review redacted config, local artifacts and approved secret-scan metadata, identity/rotation policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No prohibited secret exposure or permissive fallback is evidenced; requirements for protection and lifecycle hold.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SECRET-06
- **Control:** Ensure CI/CD secrets are unavailable to untrusted jobs, forks or unauthorized stages.
- **Verify:** Review redacted config, local artifacts and approved secret-scan metadata, identity/rotation policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No prohibited secret exposure or permissive fallback is evidenced; requirements for protection and lifecycle hold.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SECRET-07
- **Control:** Review backup and configuration exports for secure access and secret redaction.
- **Verify:** Review redacted config, local artifacts and approved secret-scan metadata, identity/rotation policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No prohibited secret exposure or permissive fallback is evidenced; requirements for protection and lifecycle hold.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SECRET-08
- **Control:** Check no fallback hardcoded credentials or unsafe default passwords.
- **Verify:** Review redacted config, local artifacts and approved secret-scan metadata, identity/rotation policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No prohibited secret exposure or permissive fallback is evidenced; requirements for protection and lifecycle hold.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SECRET-09
- **Control:** Assess emergency rotation and revocation path, including dependent service restart behavior.
- **Verify:** Review redacted config, local artifacts and approved secret-scan metadata, identity/rotation policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No prohibited secret exposure or permissive fallback is evidenced; requirements for protection and lifecycle hold.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SECRET-10
- **Control:** Verify release and deployment artifacts contain only intended public configuration.
- **Verify:** Review redacted config, local artifacts and approved secret-scan metadata, identity/rotation policies.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No prohibited secret exposure or permissive fallback is evidenced; requirements for protection and lifecycle hold.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SECRET-11
- **Control:** Secret references differ across environments and do not point staging workloads to live credentials.
- **Verify:** Compare redacted configuration names and environment mapping.
- **Acceptance:** Secret references differ across environments and do not point staging workloads to live credentials.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SECRET-12
- **Control:** Application fails closed when a required signing or encryption secret is missing.
- **Verify:** Inspect startup validation and use empty synthetic config in isolated test.
- **Acceptance:** Application fails closed when a required signing or encryption secret is missing.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SECRET-13
- **Control:** Secret rotation preserves auditability without logging replacement material.
- **Verify:** Inspect rotation runbook and redaction policy.
- **Acceptance:** Secret rotation preserves auditability without logging replacement material.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SECRET-14
- **Control:** Short-lived cloud credentials are preferred over long-lived service keys where available.
- **Verify:** Review authorized identity inventory and lifetime.
- **Acceptance:** Short-lived cloud credentials are preferred over long-lived service keys where available.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
