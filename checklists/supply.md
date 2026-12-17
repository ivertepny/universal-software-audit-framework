# SUPPLY — Dependencies, build integrity and supply chain

Owner prompt: devsecops. References: SSDF, SLSA, CWE (thematic).

**Domain evidence gate:** All in-scope artifacts/dependencies have required trust, inventory and risk disposition evidence.

### SUPPLY-01
- **Control:** Inventory dependencies including transitive dependencies, plugins, container OS packages and mobile SDKs.
- **Verify:** Inventory locked dependencies, provenance, supported versions and advisory snapshot; confirm applicability.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All in-scope artifacts/dependencies have required trust, inventory and risk disposition evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SUPPLY-02
- **Control:** Compare actual locked versions against approved advisory data; record database freshness and affected versions.
- **Verify:** Inventory locked dependencies, provenance, supported versions and advisory snapshot; confirm applicability.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All in-scope artifacts/dependencies have required trust, inventory and risk disposition evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SUPPLY-03
- **Control:** Verify applicability/reachability of reported vulnerabilities and note uncertainty; prioritize exposed critical components.
- **Verify:** Inventory locked dependencies, provenance, supported versions and advisory snapshot; confirm applicability.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All in-scope artifacts/dependencies have required trust, inventory and risk disposition evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SUPPLY-04
- **Control:** Review abandoned packages, unsupported runtimes, duplicate versions and upgrade strategy.
- **Verify:** Inventory locked dependencies, provenance, supported versions and advisory snapshot; confirm applicability.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All in-scope artifacts/dependencies have required trust, inventory and risk disposition evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SUPPLY-05
- **Control:** Check lockfile consistency, deterministic/reproducible installation and dependency pinning.
- **Verify:** Inventory locked dependencies, provenance, supported versions and advisory snapshot; confirm applicability.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All in-scope artifacts/dependencies have required trust, inventory and risk disposition evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SUPPLY-06
- **Control:** Assess dependency sources, registry trust, private namespace protection and dependency confusion risk.
- **Verify:** Inventory locked dependencies, provenance, supported versions and advisory snapshot; confirm applicability.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All in-scope artifacts/dependencies have required trust, inventory and risk disposition evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SUPPLY-07
- **Control:** Review build/install scripts, binary downloads and externally sourced code/plugin trust.
- **Verify:** Inventory locked dependencies, provenance, supported versions and advisory snapshot; confirm applicability.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All in-scope artifacts/dependencies have required trust, inventory and risk disposition evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SUPPLY-08
- **Control:** Generate or assess SBOM (CycloneDX/SPDX) when compatible and permitted.
- **Verify:** Inventory locked dependencies, provenance, supported versions and advisory snapshot; confirm applicability.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All in-scope artifacts/dependencies have required trust, inventory and risk disposition evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SUPPLY-09
- **Control:** Check signing, provenance/attestations, checksum verification and artifact immutability where required.
- **Verify:** Inventory locked dependencies, provenance, supported versions and advisory snapshot; confirm applicability.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All in-scope artifacts/dependencies have required trust, inventory and risk disposition evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SUPPLY-10
- **Control:** Review license obligations, inventory and exception process; do not assert legal compliance without specialist validation.
- **Verify:** Inventory locked dependencies, provenance, supported versions and advisory snapshot; confirm applicability.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All in-scope artifacts/dependencies have required trust, inventory and risk disposition evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SUPPLY-11
- **Control:** Verify dependency scanning/update ownership and documented risk acceptance.
- **Verify:** Inventory locked dependencies, provenance, supported versions and advisory snapshot; confirm applicability.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All in-scope artifacts/dependencies have required trust, inventory and risk disposition evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SUPPLY-12
- **Control:** Advisory matches are distinguished by ecosystem, package identity and actual resolved version.
- **Verify:** Review lockfile coordinates against advisory records.
- **Acceptance:** Advisory matches are distinguished by ecosystem, package identity and actual resolved version.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SUPPLY-13
- **Control:** Vendored code and generated binaries have origin and version metadata.
- **Verify:** Inspect third-party inventory and verification records.
- **Acceptance:** Vendored code and generated binaries have origin and version metadata.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SUPPLY-14
- **Control:** Dependency exception has owner, justification, expiry and compensating measure.
- **Verify:** Review waiver register and expired entries.
- **Acceptance:** Dependency exception has owner, justification, expiry and compensating measure.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### SUPPLY-15
- **Control:** A build artifact is traceable to approved source commit and builder identity.
- **Verify:** Review provenance metadata and release manifest.
- **Acceptance:** A build artifact is traceable to approved source commit and builder identity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
