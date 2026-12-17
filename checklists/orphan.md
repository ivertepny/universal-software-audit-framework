# ORPHAN — Asset retirement, orphaned resources and end of life

Owner prompt: architecture. References: SSDF, AWS-WA (thematic).

**Domain evidence gate:** Retired/unused assets are accounted for and appropriately disabled, removed or exception-tracked.

### ORPHAN-01
- **Control:** Unused service accounts have retirement and credential revocation lifecycle.
- **Verify:** Reconcile identity inventory and owner-approved activity metadata.
- **Acceptance:** Unused service accounts have retirement and credential revocation lifecycle.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ORPHAN-02
- **Control:** Decommissioned environments have documented infrastructure, DNS, access and data disposal checks.
- **Verify:** Review asset lifecycle records; record missing evidence.
- **Acceptance:** Decommissioned environments have documented infrastructure, DNS, access and data disposal checks.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ORPHAN-03
- **Control:** Abandoned feature flags cannot leave privileged/debug features exposed.
- **Verify:** Inspect flags and intended production configuration.
- **Acceptance:** Abandoned feature flags cannot leave privileged/debug features exposed.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ORPHAN-04
- **Control:** Deprecated APIs have an explicit sunset plan and consumer ownership.
- **Verify:** Review route inventory, deprecation documentation and client dependencies.
- **Acceptance:** Deprecated APIs have an explicit sunset plan and consumer ownership.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ORPHAN-05
- **Control:** Historical backup sets are tracked even after service replacement.
- **Verify:** Compare storage inventory and retention policies.
- **Acceptance:** Historical backup sets are tracked even after service replacement.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ORPHAN-06
- **Control:** Unused queues and scheduled jobs do not continue side effects after feature retirement.
- **Verify:** Inspect worker config and ownership records.
- **Acceptance:** Unused queues and scheduled jobs do not continue side effects after feature retirement.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ORPHAN-07
- **Control:** Documentation links to retired systems are updated or removed.
- **Verify:** Reconcile docs with current asset list without browsing unauthorized endpoints.
- **Acceptance:** Documentation links to retired systems are updated or removed.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ORPHAN-08
- **Control:** Unused application permissions and SDKs are removed from release artifacts.
- **Verify:** Compare permission/SDK inventory against active features.
- **Acceptance:** Unused application permissions and SDKs are removed from release artifacts.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
