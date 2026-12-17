# OSINT — Authorized public exposure and OSINT

Owner prompt: osint. References: WSTG (thematic).

**Domain evidence gate:** Observed authorized assets and intended exposure agree; unresolved ownership/exposure remains PARTIAL. No live verification without approval.

### OSINT-01
- **Control:** Inventory explicitly authorized domains, DNS entries, certificates, infrastructure endpoints and released app identifiers using approved sources.
- **Verify:** Compare owner-approved asset inventory to permitted passive public metadata; record observation date and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed authorized assets and intended exposure agree; unresolved ownership/exposure remains PARTIAL. No live verification without approval.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OSINT-02
- **Control:** Review public metadata for unintentionally disclosed internal hostnames, addresses, environment names and service details.
- **Verify:** Compare owner-approved asset inventory to permitted passive public metadata; record observation date and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed authorized assets and intended exposure agree; unresolved ownership/exposure remains PARTIAL. No live verification without approval.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OSINT-03
- **Control:** Compare approved public asset inventory with known deployment inventory; flag unexpected exposure and ownership gaps.
- **Verify:** Compare owner-approved asset inventory to permitted passive public metadata; record observation date and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed authorized assets and intended exposure agree; unresolved ownership/exposure remains PARTIAL. No live verification without approval.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OSINT-04
- **Control:** Review authorized public code/docs/packages/releases for inadvertent secret or sensitive configuration disclosure without reproducing values.
- **Verify:** Compare owner-approved asset inventory to permitted passive public metadata; record observation date and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed authorized assets and intended exposure agree; unresolved ownership/exposure remains PARTIAL. No live verification without approval.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OSINT-05
- **Control:** Check organization-approved findings for exposed object storage, dashboards, admin/debug endpoints or stale staging endpoints; do not access discovered assets without approval.
- **Verify:** Compare owner-approved asset inventory to permitted passive public metadata; record observation date and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed authorized assets and intended exposure agree; unresolved ownership/exposure remains PARTIAL. No live verification without approval.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OSINT-06
- **Control:** Review exposed API documentation, source maps, app binaries and metadata for sensitive information.
- **Verify:** Compare owner-approved asset inventory to permitted passive public metadata; record observation date and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed authorized assets and intended exposure agree; unresolved ownership/exposure remains PARTIAL. No live verification without approval.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OSINT-07
- **Control:** Identify dangling DNS records and abandoned third-party integrations; confirm lifecycle ownership from authorized records, not takeover attempts.
- **Verify:** Compare owner-approved asset inventory to permitted passive public metadata; record observation date and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed authorized assets and intended exposure agree; unresolved ownership/exposure remains PARTIAL. No live verification without approval.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OSINT-08
- **Control:** Review public security reporting/contact mechanisms and exposed operational metadata.
- **Verify:** Compare owner-approved asset inventory to permitted passive public metadata; record observation date and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed authorized assets and intended exposure agree; unresolved ownership/exposure remains PARTIAL. No live verification without approval.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OSINT-09
- **Control:** Check whether public release artifacts accidentally include test data, developer notes or internal identifiers.
- **Verify:** Compare owner-approved asset inventory to permitted passive public metadata; record observation date and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed authorized assets and intended exposure agree; unresolved ownership/exposure remains PARTIAL. No live verification without approval.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OSINT-10
- **Control:** Record passive-source dates, asset ownership, permitted scope and unverified exposure; never validate leaked credentials.
- **Verify:** Compare owner-approved asset inventory to permitted passive public metadata; record observation date and ownership.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Observed authorized assets and intended exposure agree; unresolved ownership/exposure remains PARTIAL. No live verification without approval.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OSINT-11
- **Control:** Public asset inventory entries include owner, environment, purpose and confirmed authorization boundary.
- **Verify:** Compare approved inventory records against passive metadata; mark unknown owners unverified.
- **Acceptance:** Public asset inventory entries include owner, environment, purpose and confirmed authorization boundary.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OSINT-12
- **Control:** Certificate expiry and renewal ownership are tracked for authorized public services.
- **Verify:** Inspect approved certificate inventory metadata and notification policy.
- **Acceptance:** Certificate expiry and renewal ownership are tracked for authorized public services.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OSINT-13
- **Control:** Public DNS records referring to external services have an owner and decommissioning plan.
- **Verify:** Compare authorized DNS snapshot to service inventory; do not pursue takeover.
- **Acceptance:** Public DNS records referring to external services have an owner and decommissioning plan.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OSINT-14
- **Control:** Publicly released mobile store privacy disclosures match declared SDK/data inventory.
- **Verify:** Compare authorized listing and release documentation; do not collect user profiles.
- **Acceptance:** Publicly released mobile store privacy disclosures match declared SDK/data inventory.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OSINT-15
- **Control:** Security disclosure contact and supported product versions are published where organizational policy requires.
- **Verify:** Review the owner's published metadata and support policy.
- **Acceptance:** Security disclosure contact and supported product versions are published where organizational policy requires.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### OSINT-16
- **Control:** Approved public cloud endpoints expose only intended environment labels and services.
- **Verify:** Compare authorized public metadata with cloud inventory; no probing.
- **Acceptance:** Approved public cloud endpoints expose only intended environment labels and services.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
