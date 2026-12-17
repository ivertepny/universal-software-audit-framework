# MOBSEC — Mobile application security and privacy (Android, iOS, Flutter)

Owner prompt: mobile. References: MAS (thematic).

**Domain evidence gate:** Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.

### MOBSEC-01
- **Control:** Review sensitive storage, encrypted preferences, platform keystore/keychain use and accessibility flags.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-02
- **Control:** Check tokens, PII and sensitive content exposure via logs, analytics, crash reports and local files.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-03
- **Control:** Verify Android manifest/iOS entitlements, exported components, app groups and permissions follow least privilege.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-04
- **Control:** Review Android intents, deep links/app links, iOS universal links and URL schemes for safe validation and authorization.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-05
- **Control:** Assess network TLS, cleartext policy, certificate validation and debug trust configuration; evaluate pinning only where threat model warrants it.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-06
- **Control:** Review WebView JavaScript/native bridge, content origins, navigation restrictions and custom URL handling.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-07
- **Control:** Check clipboard, screenshots, task-switcher snapshots, keyboard/autofill, share intents and notification previews for sensitive exposure.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-08
- **Control:** Review backup eligibility, migration and restoration of sensitive local files/data.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-09
- **Control:** Inspect release signing, debug flags, developer menus, test endpoints and embedded secrets in approved build artifacts.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-10
- **Control:** Assess tampering/resilience controls according to threat model; do not rely on device checks instead of backend authorization.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-11
- **Control:** Verify biometric authentication and local lock behavior rely on proper platform key protection where applicable.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-12
- **Control:** Review session timeout, background/foreground transitions, logout and remote revocation.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-13
- **Control:** Review local database encryption, offline cache isolation, cleanup and data retention.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-14
- **Control:** Check code/SDK privacy configuration, tracking consent and sensitive permission disclosure.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-15
- **Control:** Verify third-party auth callback routing, PKCE where applicable, deep link binding and account switching.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-16
- **Control:** Evaluate security of push notification content, device registration and token-to-account binding.
- **Verify:** Review release artifact, manifest/entitlements, storage, network and auth paths; approved emulator/device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Relevant platform security and privacy constraints hold on supported release artifacts and documented devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-17
- **Control:** Sensitive notifications require device unlock or hide content as specified by product policy.
- **Verify:** Review notification category/channel and device settings.
- **Acceptance:** Sensitive notifications require device unlock or hide content as specified by product policy.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-18
- **Control:** A universal-link association is limited to intended signed application identity/domain.
- **Verify:** Inspect app entitlement/association metadata and approved artifact.
- **Acceptance:** A universal-link association is limited to intended signed application identity/domain.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-19
- **Control:** Biometric enrollment changes follow documented key invalidation and recovery policy.
- **Verify:** Review platform auth/key options and device-matrix test plan.
- **Acceptance:** Biometric enrollment changes follow documented key invalidation and recovery policy.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-20
- **Control:** Debug trust overrides are excluded from release build configuration.
- **Verify:** Compare release/debug manifests or configurations.
- **Acceptance:** Debug trust overrides are excluded from release build configuration.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-21
- **Control:** Android pending intents use appropriate explicit target and mutability constraints.
- **Verify:** Review native intent creation and release manifest.
- **Acceptance:** Android pending intents use appropriate explicit target and mutability constraints.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-22
- **Control:** iOS shared app-group containers do not extend sensitive access beyond intended extensions.
- **Verify:** Review entitlements and storage usage.
- **Acceptance:** iOS shared app-group containers do not extend sensitive access beyond intended extensions.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-23
- **Control:** Authentication handoff between app and browser binds the callback to the initiating session.
- **Verify:** Trace OAuth state/PKCE and synthetic callback mismatch.
- **Acceptance:** Authentication handoff between app and browser binds the callback to the initiating session.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBSEC-24
- **Control:** Local offline records are partitioned by account and removed according to logout policy.
- **Verify:** Review persistence keys and account switch tests.
- **Acceptance:** Local offline records are partitioned by account and removed according to logout policy.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
