# OBS — Observability, operations and incident response

Owner prompt: reliability. References: SRE, AWS-WA (thematic).

**Domain evidence gate:** Required signals are observable, actionable, redacted and owned.

### OBS-01
- **Control:** Verify structured logs and correlation IDs across requests, async jobs and external calls.
- **Verify:** Review metrics, alerts, structured logs, traces and approved sanitized telemetry against risk inventory.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Required signals are observable, actionable, redacted and owned.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OBS-02
- **Control:** Review masking of credentials, PII, payment/health data, and controlled access to logs.
- **Verify:** Review metrics, alerts, structured logs, traces and approved sanitized telemetry against risk inventory.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Required signals are observable, actionable, redacted and owned.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OBS-03
- **Control:** Check metrics for traffic, errors, latency, saturation, memory, DB, queues and external dependencies.
- **Verify:** Review metrics, alerts, structured logs, traces and approved sanitized telemetry against risk inventory.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Required signals are observable, actionable, redacted and owned.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OBS-04
- **Control:** Verify tracing propagation and sampling for critical paths without unnecessary sensitive payloads.
- **Verify:** Review metrics, alerts, structured logs, traces and approved sanitized telemetry against risk inventory.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Required signals are observable, actionable, redacted and owned.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OBS-05
- **Control:** Check that metrics/alerts cover business invariants, failed payments, queue backlog and fraud signals as applicable.
- **Verify:** Review metrics, alerts, structured logs, traces and approved sanitized telemetry against risk inventory.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Required signals are observable, actionable, redacted and owned.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OBS-06
- **Control:** Review health dashboards, thresholds, actionable alert routing and escalation ownership.
- **Verify:** Review metrics, alerts, structured logs, traces and approved sanitized telemetry against risk inventory.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Required signals are observable, actionable, redacted and owned.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OBS-07
- **Control:** Verify logs and audit events record privileged actions and security-relevant changes with integrity protection.
- **Verify:** Review metrics, alerts, structured logs, traces and approved sanitized telemetry against risk inventory.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Required signals are observable, actionable, redacted and owned.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OBS-08
- **Control:** Review data retention, storage cost and access control of telemetry.
- **Verify:** Review metrics, alerts, structured logs, traces and approved sanitized telemetry against risk inventory.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Required signals are observable, actionable, redacted and owned.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OBS-09
- **Control:** Assess incident playbooks, communication, postmortems and operational training.
- **Verify:** Review metrics, alerts, structured logs, traces and approved sanitized telemetry against risk inventory.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Required signals are observable, actionable, redacted and owned.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OBS-10
- **Control:** Review detection of failed deploys, unavailability, data inconsistency and abnormal resource consumption.
- **Verify:** Review metrics, alerts, structured logs, traces and approved sanitized telemetry against risk inventory.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Required signals are observable, actionable, redacted and owned.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OBS-11
- **Control:** Verify audit evidence supports actionable diagnosis, not merely log volume.
- **Verify:** Review metrics, alerts, structured logs, traces and approved sanitized telemetry against risk inventory.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Required signals are observable, actionable, redacted and owned.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OBS-12
- **Control:** Alert routing distinguishes actionable customer impact from noisy symptoms.
- **Verify:** Review alert policy and incident records.
- **Acceptance:** Alert routing distinguishes actionable customer impact from noisy symptoms.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OBS-13
- **Control:** Security audit logs include event identity, actor, action, result and correlation metadata without secrets.
- **Verify:** Inspect schema and sanitized audited event.
- **Acceptance:** Security audit logs include event identity, actor, action, result and correlation metadata without secrets.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OBS-14
- **Control:** Trace context is constrained at trust boundaries to prevent untrusted baggage propagation.
- **Verify:** Review ingress tracing config and data policy.
- **Acceptance:** Trace context is constrained at trust boundaries to prevent untrusted baggage propagation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OBS-15
- **Control:** Alert coverage includes stale data, reconciliation failures and missed scheduled tasks.
- **Verify:** Compare critical flow inventory with alert definitions.
- **Acceptance:** Alert coverage includes stale data, reconciliation failures and missed scheduled tasks.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
