# MOBPERF — Mobile performance, lifecycle and quality

Owner prompt: mobile. References: MAS, FLUTTER, ANDROID, APPLE (thematic).

**Domain evidence gate:** Measured and functional behavior meets agreed device-specific budgets and invariants; record untested devices.

### MOBPERF-01
- **Control:** Review app startup cold/warm paths, main-thread work and network dependencies.
- **Verify:** Review lifecycle code and supported-device profiles; test repeated navigation, offline/restart and responsiveness.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured and functional behavior meets agreed device-specific budgets and invariants; record untested devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-02
- **Control:** Check Android ANR and iOS responsiveness risks; inspect UI-thread blocking and coroutine usage.
- **Verify:** Review lifecycle code and supported-device profiles; test repeated navigation, offline/restart and responsiveness.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured and functional behavior meets agreed device-specific budgets and invariants; record untested devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-03
- **Control:** Assess Flutter frame rendering, rebuild scope, expensive layout/paint and jank.
- **Verify:** Review lifecycle code and supported-device profiles; test repeated navigation, offline/restart and responsiveness.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured and functional behavior meets agreed device-specific budgets and invariants; record untested devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-04
- **Control:** Check listener/controller/stream/subscription disposal and screen/navigation lifecycle leaks.
- **Verify:** Review lifecycle code and supported-device profiles; test repeated navigation, offline/restart and responsiveness.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured and functional behavior meets agreed device-specific budgets and invariants; record untested devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-05
- **Control:** Assess retained activities/fragments/view models, Swift retain cycles and Flutter state retention.
- **Verify:** Review lifecycle code and supported-device profiles; test repeated navigation, offline/restart and responsiveness.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured and functional behavior meets agreed device-specific budgets and invariants; record untested devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-06
- **Control:** Review large images, decoding, resizing, caches and memory pressure across supported devices.
- **Verify:** Review lifecycle code and supported-device profiles; test repeated navigation, offline/restart and responsiveness.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured and functional behavior meets agreed device-specific budgets and invariants; record untested devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-07
- **Control:** Evaluate battery usage, wake locks, background tasks, polling, location and network frequency.
- **Verify:** Review lifecycle code and supported-device profiles; test repeated navigation, offline/restart and responsiveness.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured and functional behavior meets agreed device-specific budgets and invariants; record untested devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-08
- **Control:** Review offline mode, cache staleness, queued writes and synchronization conflicts.
- **Verify:** Review lifecycle code and supported-device profiles; test repeated navigation, offline/restart and responsiveness.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured and functional behavior meets agreed device-specific budgets and invariants; record untested devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-09
- **Control:** Check interrupted uploads/downloads, reconnection, background task expiry and resume behavior.
- **Verify:** Review lifecycle code and supported-device profiles; test repeated navigation, offline/restart and responsiveness.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured and functional behavior meets agreed device-specific budgets and invariants; record untested devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-10
- **Control:** Verify app state restoration after process death, restart, low-memory conditions and rotation where applicable.
- **Verify:** Review lifecycle code and supported-device profiles; test repeated navigation, offline/restart and responsiveness.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured and functional behavior meets agreed device-specific budgets and invariants; record untested devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-11
- **Control:** Review storage limits, migrations, disk cleanup and large asset delivery.
- **Verify:** Review lifecycle code and supported-device profiles; test repeated navigation, offline/restart and responsiveness.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured and functional behavior meets agreed device-specific budgets and invariants; record untested devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-12
- **Control:** Assess compatibility across OS versions, screen sizes, low-end devices, permission and network scenarios.
- **Verify:** Review lifecycle code and supported-device profiles; test repeated navigation, offline/restart and responsiveness.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured and functional behavior meets agreed device-specific budgets and invariants; record untested devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-13
- **Control:** Check accessibility: screen readers, contrast, scalable text, focus order, touch targets and meaningful labels.
- **Verify:** Review lifecycle code and supported-device profiles; test repeated navigation, offline/restart and responsiveness.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured and functional behavior meets agreed device-specific budgets and invariants; record untested devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-14
- **Control:** Profile repeated screen navigation and sustained realistic use on approved devices/emulators; record memory, CPU, frame metrics and crash evidence.
- **Verify:** Review lifecycle code and supported-device profiles; test repeated navigation, offline/restart and responsiveness.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured and functional behavior meets agreed device-specific budgets and invariants; record untested devices.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-15
- **Control:** Navigation transitions cancel stale searches and avoid rendering old account results.
- **Verify:** Test simulated slow response while switching account/navigation.
- **Acceptance:** Navigation transitions cancel stale searches and avoid rendering old account results.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-16
- **Control:** Image decoding size reflects display resolution and memory budget.
- **Verify:** Review asset sizes and decode parameters on representative devices.
- **Acceptance:** Image decoding size reflects display resolution and memory budget.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-17
- **Control:** Offline queue is bounded and retry behavior preserves ordering/invariants.
- **Verify:** Inspect queue cap and simulate approved reconnect.
- **Acceptance:** Offline queue is bounded and retry behavior preserves ordering/invariants.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-18
- **Control:** Mobile pagination avoids retaining every offscreen item indefinitely.
- **Verify:** Profile long list navigation and retention.
- **Acceptance:** Mobile pagination avoids retaining every offscreen item indefinitely.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-19
- **Control:** Slow startup dependency does not block basic app error/retry interface indefinitely.
- **Verify:** Test mocked slow service and user-visible recovery.
- **Acceptance:** Slow startup dependency does not block basic app error/retry interface indefinitely.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MOBPERF-20
- **Control:** App backgrounding stops unnecessary timers/polling while preserving durable operations.
- **Verify:** Review lifecycle handlers and device trace.
- **Acceptance:** App backgrounding stops unnecessary timers/polling while preserving durable operations.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
