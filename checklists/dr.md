# DR — Backups, disaster recovery and continuity

Owner prompt: reliability. References: SRE, AWS-WA (thematic).

**Domain evidence gate:** Recovery objectives have recent applicable isolated restore evidence, not just backup existence.

### DR-01
- **Control:** Identify critical datasets and dependencies; document RPO/RTO requirements.
- **Verify:** Review backups, recovery plan and approved restore evidence; verify consistency, RPO/RTO.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Recovery objectives have recent applicable isolated restore evidence, not just backup existence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DR-02
- **Control:** Verify scheduled backups, coverage, encryption, retention and failure notification.
- **Verify:** Review backups, recovery plan and approved restore evidence; verify consistency, RPO/RTO.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Recovery objectives have recent applicable isolated restore evidence, not just backup existence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DR-03
- **Control:** Review backup isolation and least privilege, including protection from accidental deletion or compromise.
- **Verify:** Review backups, recovery plan and approved restore evidence; verify consistency, RPO/RTO.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Recovery objectives have recent applicable isolated restore evidence, not just backup existence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DR-04
- **Control:** Check restore procedures and documented restore-test evidence; backup existence alone is not proof.
- **Verify:** Review backups, recovery plan and approved restore evidence; verify consistency, RPO/RTO.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Recovery objectives have recent applicable isolated restore evidence, not just backup existence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DR-05
- **Control:** Verify migration, rollback, restore and recovery procedures preserve critical data invariants.
- **Verify:** Review backups, recovery plan and approved restore evidence; verify consistency, RPO/RTO.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Recovery objectives have recent applicable isolated restore evidence, not just backup existence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DR-06
- **Control:** Review disaster recovery dependencies (DNS, identities, secrets, third-party providers, artifacts).
- **Verify:** Review backups, recovery plan and approved restore evidence; verify consistency, RPO/RTO.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Recovery objectives have recent applicable isolated restore evidence, not just backup existence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DR-07
- **Control:** Assess regional/zone failover requirements, testing and known limitations.
- **Verify:** Review backups, recovery plan and approved restore evidence; verify consistency, RPO/RTO.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Recovery objectives have recent applicable isolated restore evidence, not just backup existence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DR-08
- **Control:** Review restoration of storage, queues and derived data consistency.
- **Verify:** Review backups, recovery plan and approved restore evidence; verify consistency, RPO/RTO.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Recovery objectives have recent applicable isolated restore evidence, not just backup existence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DR-09
- **Control:** Verify recovery access, ownership, escalation and communication plans.
- **Verify:** Review backups, recovery plan and approved restore evidence; verify consistency, RPO/RTO.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Recovery objectives have recent applicable isolated restore evidence, not just backup existence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DR-10
- **Control:** Measure RPO/RTO only through approved exercises; record missing or stale evidence.
- **Verify:** Review backups, recovery plan and approved restore evidence; verify consistency, RPO/RTO.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Recovery objectives have recent applicable isolated restore evidence, not just backup existence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DR-11
- **Control:** Recovery test validates restored application schema compatibility, not just database availability.
- **Verify:** Review restore exercise evidence and required acceptance tests.
- **Acceptance:** Recovery test validates restored application schema compatibility, not just database availability.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DR-12
- **Control:** Recovery ownership covers identity, secrets and deployment tooling when primary systems unavailable.
- **Verify:** Inspect dependency runbook and access plan.
- **Acceptance:** Recovery ownership covers identity, secrets and deployment tooling when primary systems unavailable.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### DR-13
- **Control:** Backup restore validation checks object-file references and derived record consistency.
- **Verify:** Review recovery fixture and integrity checks.
- **Acceptance:** Backup restore validation checks object-file references and derived record consistency.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
