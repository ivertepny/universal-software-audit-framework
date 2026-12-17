# INV — Architecture, boundaries and asset inventory

Owner prompt: architecture. References: SSDF, AWS-WA (thematic).

**Domain evidence gate:** All relevant assets and boundaries are enumerated and reconciled; discrepancies have an owner.

### INV-01
- **Control:** Enumerate executable services, clients, workers, scheduled jobs, administrative interfaces, test services and internal APIs; reconcile with deployment manifests.
- **Verify:** Reconcile manifests, routes, dependencies, deployment evidence and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant assets and boundaries are enumerated and reconciled; discrepancies have an owner.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INV-02
- **Control:** Identify every exposed route, resolver, message consumer, webhook and deep-link entry point; flag unowned or undocumented interfaces.
- **Verify:** Reconcile manifests, routes, dependencies, deployment evidence and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant assets and boundaries are enumerated and reconciled; discrepancies have an owner.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INV-03
- **Control:** Map identities, roles, trust boundaries, data flows and privileged operations across services and client/server boundaries.
- **Verify:** Reconcile manifests, routes, dependencies, deployment evidence and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant assets and boundaries are enumerated and reconciled; discrepancies have an owner.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INV-04
- **Control:** Detect undocumented side dependencies, external API integrations, legacy modules, orphaned endpoints and abandoned environments.
- **Verify:** Reconcile manifests, routes, dependencies, deployment evidence and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant assets and boundaries are enumerated and reconciled; discrepancies have an owner.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INV-05
- **Control:** Verify sensitive data classification, storage locations, transfers and retention across all components.
- **Verify:** Reconcile manifests, routes, dependencies, deployment evidence and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant assets and boundaries are enumerated and reconciled; discrepancies have an owner.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INV-06
- **Control:** Determine shared resources, tenant boundaries, namespace collisions and isolation assumptions.
- **Verify:** Reconcile manifests, routes, dependencies, deployment evidence and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant assets and boundaries are enumerated and reconciled; discrepancies have an owner.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INV-07
- **Control:** Check architecture diagrams and API documentation against implementation and deployment evidence.
- **Verify:** Reconcile manifests, routes, dependencies, deployment evidence and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant assets and boundaries are enumerated and reconciled; discrepancies have an owner.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INV-08
- **Control:** Identify critical paths, service dependencies, blast radius and single points of failure.
- **Verify:** Reconcile manifests, routes, dependencies, deployment evidence and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant assets and boundaries are enumerated and reconciled; discrepancies have an owner.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INV-09
- **Control:** Verify separate development/test/staging/production configuration and data isolation.
- **Verify:** Reconcile manifests, routes, dependencies, deployment evidence and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant assets and boundaries are enumerated and reconciled; discrepancies have an owner.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INV-10
- **Control:** Map ownership, escalation path and operational responsibility for critical assets.
- **Verify:** Reconcile manifests, routes, dependencies, deployment evidence and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant assets and boundaries are enumerated and reconciled; discrepancies have an owner.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INV-11
- **Control:** Generated clients are traced to the contract version and backend API version they consume.
- **Verify:** Compare generated metadata, API specs and deployment inventory.
- **Acceptance:** Generated clients are traced to the contract version and backend API version they consume.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INV-12
- **Control:** Internal event schemas have producers, consumers and schema owner documented.
- **Verify:** Inspect message definitions and queue inventory.
- **Acceptance:** Internal event schemas have producers, consumers and schema owner documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INV-13
- **Control:** Critical feature flags record owners, intended lifetime and security-sensitive behavior.
- **Verify:** Review flag definitions and configuration; identify stale flags.
- **Acceptance:** Critical feature flags record owners, intended lifetime and security-sensitive behavior.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INV-14
- **Control:** Public support/maintenance schedules are tracked for each deployed runtime version.
- **Verify:** Compare manifests with approved vendor support information.
- **Acceptance:** Public support/maintenance schedules are tracked for each deployed runtime version.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
