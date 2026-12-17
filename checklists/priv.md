# PRIV — Privacy and data governance

Owner prompt: privacy. References: MAS, ASVS, SSDF (thematic).

**Domain evidence gate:** Technical controls satisfy documented privacy requirements; legal compliance is not inferred.

### PRIV-01
- **Control:** Map personal/sensitive data categories, collection purpose, processors and storage/transfers.
- **Verify:** Map data flow, retention, access, synthetic lifecycle and policy documentation; request specialist review of legal questions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Technical controls satisfy documented privacy requirements; legal compliance is not inferred.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-02
- **Control:** Check data minimization, scope of collection, least privilege and masking.
- **Verify:** Map data flow, retention, access, synthetic lifecycle and policy documentation; request specialist review of legal questions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Technical controls satisfy documented privacy requirements; legal compliance is not inferred.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-03
- **Control:** Review consent/preferences where required, withdrawal, deletion and retention policies.
- **Verify:** Map data flow, retention, access, synthetic lifecycle and policy documentation; request specialist review of legal questions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Technical controls satisfy documented privacy requirements; legal compliance is not inferred.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-04
- **Control:** Assess data subject workflows, exports, deletion and account closure for completeness.
- **Verify:** Map data flow, retention, access, synthetic lifecycle and policy documentation; request specialist review of legal questions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Technical controls satisfy documented privacy requirements; legal compliance is not inferred.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-05
- **Control:** Check sensitive data in logs, analytics, crash reporting, notifications and third-party SDKs.
- **Verify:** Map data flow, retention, access, synthetic lifecycle and policy documentation; request specialist review of legal questions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Technical controls satisfy documented privacy requirements; legal compliance is not inferred.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-06
- **Control:** Review separation of production data from developer/test environments.
- **Verify:** Map data flow, retention, access, synthetic lifecycle and policy documentation; request specialist review of legal questions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Technical controls satisfy documented privacy requirements; legal compliance is not inferred.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-07
- **Control:** Verify encryption and access logging for sensitive data and exports.
- **Verify:** Map data flow, retention, access, synthetic lifecycle and policy documentation; request specialist review of legal questions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Technical controls satisfy documented privacy requirements; legal compliance is not inferred.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-08
- **Control:** Assess backup retention, deletion behavior and residual copies.
- **Verify:** Map data flow, retention, access, synthetic lifecycle and policy documentation; request specialist review of legal questions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Technical controls satisfy documented privacy requirements; legal compliance is not inferred.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-09
- **Control:** Review cross-border processing, vendor inventory and documented contractual requirements with compliance specialists.
- **Verify:** Map data flow, retention, access, synthetic lifecycle and policy documentation; request specialist review of legal questions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Technical controls satisfy documented privacy requirements; legal compliance is not inferred.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-10
- **Control:** Verify privacy-preserving telemetry, pseudonymization/redaction and aggregation where applicable.
- **Verify:** Map data flow, retention, access, synthetic lifecycle and policy documentation; request specialist review of legal questions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Technical controls satisfy documented privacy requirements; legal compliance is not inferred.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-11
- **Control:** Review incident response, data breach escalation and retention/legal hold conflicts with appropriate owners.
- **Verify:** Map data flow, retention, access, synthetic lifecycle and policy documentation; request specialist review of legal questions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Technical controls satisfy documented privacy requirements; legal compliance is not inferred.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-12
- **Control:** Check applicable regulatory/control requirements (GDPR, HIPAA, PCI DSS, etc.) as scope dictates; report gaps without claiming certification.
- **Verify:** Map data flow, retention, access, synthetic lifecycle and policy documentation; request specialist review of legal questions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Technical controls satisfy documented privacy requirements; legal compliance is not inferred.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-13
- **Control:** Data export process reauthenticates where justified and delivers to an authorized recipient.
- **Verify:** Review export request and delivery role tests.
- **Acceptance:** Data export process reauthenticates where justified and delivers to an authorized recipient.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-14
- **Control:** Analytics event schema prohibits free-form sensitive data where feasible.
- **Verify:** Inspect event schema and redacted examples.
- **Acceptance:** Analytics event schema prohibits free-form sensitive data where feasible.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-15
- **Control:** Data deletion propagates to search index, caches, file derivatives and external processors as applicable.
- **Verify:** Map deletion workflow and synthetic deletion verification.
- **Acceptance:** Data deletion propagates to search index, caches, file derivatives and external processors as applicable.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-16
- **Control:** Consent and preference changes propagate to downstream collection/processing systems.
- **Verify:** Inspect event flow and local opt-out fixture.
- **Acceptance:** Consent and preference changes propagate to downstream collection/processing systems.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PRIV-17
- **Control:** Retention job distinguishes legal hold and ordinary expiration using documented policy.
- **Verify:** Inspect hold predicates and synthetic lifecycle fixture.
- **Acceptance:** Retention job distinguishes legal hold and ordinary expiration using documented policy.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
