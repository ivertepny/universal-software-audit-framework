# CONTAINER — Container, Kubernetes and IaC

Owner prompt: cloud. References: SSDF, AWS-WA (thematic).

**Domain evidence gate:** Build and runtime isolation, permissions and lifecycle controls are met in applicable deployed configurations.

### CONTAINER-01
- **Control:** Review minimal base images, pinned versions/digests, patch strategy and provenance.
- **Verify:** Inspect image/build manifests, workload identities, policy/IaC and approved artifact snapshots.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Build and runtime isolation, permissions and lifecycle controls are met in applicable deployed configurations.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-02
- **Control:** Check containers run with appropriate non-root/least-privilege settings, capabilities and filesystem access.
- **Verify:** Inspect image/build manifests, workload identities, policy/IaC and approved artifact snapshots.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Build and runtime isolation, permissions and lifecycle controls are met in applicable deployed configurations.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-03
- **Control:** Verify no secrets embedded in images, layers, environment files or build logs.
- **Verify:** Inspect image/build manifests, workload identities, policy/IaC and approved artifact snapshots.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Build and runtime isolation, permissions and lifecycle controls are met in applicable deployed configurations.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-04
- **Control:** Review container resource requests/limits, probes, restart and shutdown behavior.
- **Verify:** Inspect image/build manifests, workload identities, policy/IaC and approved artifact snapshots.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Build and runtime isolation, permissions and lifecycle controls are met in applicable deployed configurations.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-05
- **Control:** Check Kubernetes RBAC, service accounts, namespaces and network policies.
- **Verify:** Inspect image/build manifests, workload identities, policy/IaC and approved artifact snapshots.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Build and runtime isolation, permissions and lifecycle controls are met in applicable deployed configurations.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-06
- **Control:** Assess privileged pods, host namespace/access, mounts and admission controls.
- **Verify:** Inspect image/build manifests, workload identities, policy/IaC and approved artifact snapshots.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Build and runtime isolation, permissions and lifecycle controls are met in applicable deployed configurations.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-07
- **Control:** Review storage classes, PVCs, backups and stateful workload recovery.
- **Verify:** Inspect image/build manifests, workload identities, policy/IaC and approved artifact snapshots.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Build and runtime isolation, permissions and lifecycle controls are met in applicable deployed configurations.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-08
- **Control:** Check image registry access, vulnerability scanning and release immutability.
- **Verify:** Inspect image/build manifests, workload identities, policy/IaC and approved artifact snapshots.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Build and runtime isolation, permissions and lifecycle controls are met in applicable deployed configurations.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-09
- **Control:** Review Terraform state confidentiality, locking, remote backend and access control.
- **Verify:** Inspect image/build manifests, workload identities, policy/IaC and approved artifact snapshots.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Build and runtime isolation, permissions and lifecycle controls are met in applicable deployed configurations.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-10
- **Control:** Assess IaC plan/review process, policy enforcement, destructive-change protection and drift.
- **Verify:** Inspect image/build manifests, workload identities, policy/IaC and approved artifact snapshots.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Build and runtime isolation, permissions and lifecycle controls are met in applicable deployed configurations.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-11
- **Control:** Check environment-specific modules/variables and inadvertent public defaults.
- **Verify:** Inspect image/build manifests, workload identities, policy/IaC and approved artifact snapshots.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Build and runtime isolation, permissions and lifecycle controls are met in applicable deployed configurations.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-12
- **Control:** Verify rollback and ownership of infrastructure resources; no live changes in audit.
- **Verify:** Inspect image/build manifests, workload identities, policy/IaC and approved artifact snapshots.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Build and runtime isolation, permissions and lifecycle controls are met in applicable deployed configurations.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-13
- **Control:** Build context excludes local credentials, git metadata and unnecessary test data.
- **Verify:** Review dockerignore/build instructions without exposing values.
- **Acceptance:** Build context excludes local credentials, git metadata and unnecessary test data.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-14
- **Control:** Multi-stage build copies only approved runtime artifacts.
- **Verify:** Inspect Dockerfile stages and final image inventory.
- **Acceptance:** Multi-stage build copies only approved runtime artifacts.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-15
- **Control:** Kubernetes secrets are not mounted into unrelated containers or broad service accounts.
- **Verify:** Inspect workload manifest references and RBAC.
- **Acceptance:** Kubernetes secrets are not mounted into unrelated containers or broad service accounts.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-16
- **Control:** Network policy includes egress requirements and DNS allowance where applicable.
- **Verify:** Review intended connectivity against declared rules.
- **Acceptance:** Network policy includes egress requirements and DNS allowance where applicable.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-17
- **Control:** Terraform modules and providers are versioned and have trusted sources.
- **Verify:** Inspect required_providers/module refs and lockfile.
- **Acceptance:** Terraform modules and providers are versioned and have trusted sources.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### CONTAINER-18
- **Control:** Kubernetes disruption budgets and rollout settings align with availability constraints.
- **Verify:** Review replicas, topology and deployment strategy.
- **Acceptance:** Kubernetes disruption budgets and rollout settings align with availability constraints.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
