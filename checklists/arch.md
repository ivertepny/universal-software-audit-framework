# ARCH — Architecture, maintainability and engineering quality

Owner prompt: architecture. References: AWS-WA, SSDF (thematic).

**Domain evidence gate:** Observed architecture supports stated quality goals and constraints, with risks/decisions documented.

### ARCH-01
- **Control:** Review separation of responsibilities, domain boundaries and dependency direction.
- **Verify:** Trace module dependencies, contracts, responsibilities, documented decisions and critical paths.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed architecture supports stated quality goals and constraints, with risks/decisions documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ARCH-02
- **Control:** Assess excessive coupling, circular imports, shared mutable state and hidden dependencies.
- **Verify:** Trace module dependencies, contracts, responsibilities, documented decisions and critical paths.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed architecture supports stated quality goals and constraints, with risks/decisions documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ARCH-03
- **Control:** Check duplicated critical business logic and inconsistent validation across modules.
- **Verify:** Trace module dependencies, contracts, responsibilities, documented decisions and critical paths.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed architecture supports stated quality goals and constraints, with risks/decisions documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ARCH-04
- **Control:** Evaluate complexity, oversized functions/services and fragile abstractions against change risk.
- **Verify:** Trace module dependencies, contracts, responsibilities, documented decisions and critical paths.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed architecture supports stated quality goals and constraints, with risks/decisions documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ARCH-05
- **Control:** Review error propagation, exception swallowing and type safety/null handling.
- **Verify:** Trace module dependencies, contracts, responsibilities, documented decisions and critical paths.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed architecture supports stated quality goals and constraints, with risks/decisions documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ARCH-06
- **Control:** Check contract clarity, API versioning and schema compatibility across service boundaries.
- **Verify:** Trace module dependencies, contracts, responsibilities, documented decisions and critical paths.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed architecture supports stated quality goals and constraints, with risks/decisions documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ARCH-07
- **Control:** Review configuration management and environment-specific behavior for predictable deployments.
- **Verify:** Trace module dependencies, contracts, responsibilities, documented decisions and critical paths.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed architecture supports stated quality goals and constraints, with risks/decisions documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ARCH-08
- **Control:** Evaluate dependency selection, deprecated APIs and unsupported runtime/framework versions.
- **Verify:** Trace module dependencies, contracts, responsibilities, documented decisions and critical paths.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed architecture supports stated quality goals and constraints, with risks/decisions documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ARCH-09
- **Control:** Assess testability of business logic, explicit dependencies and deterministic behavior.
- **Verify:** Trace module dependencies, contracts, responsibilities, documented decisions and critical paths.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed architecture supports stated quality goals and constraints, with risks/decisions documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ARCH-10
- **Control:** Check maintainability of feature flags and removal of dead code/obsolete paths.
- **Verify:** Trace module dependencies, contracts, responsibilities, documented decisions and critical paths.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed architecture supports stated quality goals and constraints, with risks/decisions documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ARCH-11
- **Control:** Review documentation accuracy, onboarding, local reproducibility and owner accountability.
- **Verify:** Trace module dependencies, contracts, responsibilities, documented decisions and critical paths.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed architecture supports stated quality goals and constraints, with risks/decisions documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ARCH-12
- **Control:** Identify risky architectural trade-offs and propose context-specific alternatives, not dogmatic rewrites.
- **Verify:** Trace module dependencies, contracts, responsibilities, documented decisions and critical paths.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed architecture supports stated quality goals and constraints, with risks/decisions documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ARCH-13
- **Control:** Domain invariants are implemented at a single authoritative boundary where feasible.
- **Verify:** Trace duplicate validations across services and compare expected behavior.
- **Acceptance:** Domain invariants are implemented at a single authoritative boundary where feasible.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ARCH-14
- **Control:** Cross-service schema evolution handles unknown fields and version skew deliberately.
- **Verify:** Review compatibility policy and message fixtures.
- **Acceptance:** Cross-service schema evolution handles unknown fields and version skew deliberately.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ARCH-15
- **Control:** Critical write operations have a documented source of truth independent of client-side state.
- **Verify:** Map storage and orchestration paths and validate ownership.
- **Acceptance:** Critical write operations have a documented source of truth independent of client-side state.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ARCH-16
- **Control:** Migration off a deprecated external integration has a defined rollback and compatibility path.
- **Verify:** Check migration plan and fallback assumptions.
- **Acceptance:** Migration off a deprecated external integration has a defined rollback and compatibility path.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
