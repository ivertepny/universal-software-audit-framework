# FLUT — Flutter, Dart, Android/Kotlin and iOS/Swift specifics

Owner prompt: mobile. References: FLUTTER, ANDROID, APPLE, MAS (thematic).

**Domain evidence gate:** Framework-specific lifecycle, security and performance behavior satisfies device/platform criteria.

### FLUT-01
- **Control:** Inspect Flutter widgets/providers/blocs and state lifecycle for unbounded rebuilds or retained state.
- **Verify:** Inspect Flutter Dart/native settings, task/listener ownership and supported release artifact; approved device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Framework-specific lifecycle, security and performance behavior satisfies device/platform criteria.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-02
- **Control:** Review dispose/cancel behavior of controllers, focus nodes, stream subscriptions, timers and animation controllers.
- **Verify:** Inspect Flutter Dart/native settings, task/listener ownership and supported release artifact; approved device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Framework-specific lifecycle, security and performance behavior satisfies device/platform criteria.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-03
- **Control:** Review Dart isolates, async work, exception paths, image/cache bounds and large allocations.
- **Verify:** Inspect Flutter Dart/native settings, task/listener ownership and supported release artifact; approved device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Framework-specific lifecycle, security and performance behavior satisfies device/platform criteria.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-04
- **Control:** Check Flutter platform channels and plugins for validation, permissions, unsafe native calls and lifecycle handling.
- **Verify:** Inspect Flutter Dart/native settings, task/listener ownership and supported release artifact; approved device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Framework-specific lifecycle, security and performance behavior satisfies device/platform criteria.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-05
- **Control:** Review Android Activity/Fragment/ViewModel lifecycle, Context references, coroutine scopes and cancellation.
- **Verify:** Inspect Flutter Dart/native settings, task/listener ownership and supported release artifact; approved device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Framework-specific lifecycle, security and performance behavior satisfies device/platform criteria.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-06
- **Control:** Check Android manifest exported components, permissions, intents and network security configuration.
- **Verify:** Inspect Flutter Dart/native settings, task/listener ownership and supported release artifact; approved device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Framework-specific lifecycle, security and performance behavior satisfies device/platform criteria.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-07
- **Control:** Review Kotlin Flow/LiveData collectors and background work lifetime under lifecycle changes.
- **Verify:** Inspect Flutter Dart/native settings, task/listener ownership and supported release artifact; approved device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Framework-specific lifecycle, security and performance behavior satisfies device/platform criteria.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-08
- **Control:** Review iOS Swift ARC retain cycles, closures, delegates and task cancellation.
- **Verify:** Inspect Flutter Dart/native settings, task/listener ownership and supported release artifact; approved device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Framework-specific lifecycle, security and performance behavior satisfies device/platform criteria.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-09
- **Control:** Check iOS entitlements, ATS, keychain accessibility, universal links and privacy manifests as applicable.
- **Verify:** Inspect Flutter Dart/native settings, task/listener ownership and supported release artifact; approved device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Framework-specific lifecycle, security and performance behavior satisfies device/platform criteria.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-10
- **Control:** Review platform-specific dependency lock/configuration, signing, release vs debug variants and app store artifact contents.
- **Verify:** Inspect Flutter Dart/native settings, task/listener ownership and supported release artifact; approved device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Framework-specific lifecycle, security and performance behavior satisfies device/platform criteria.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-11
- **Control:** Assess physical-device/emulator profiling with Flutter DevTools, Android profiling/LeakCanary or Xcode Instruments when approved.
- **Verify:** Inspect Flutter Dart/native settings, task/listener ownership and supported release artifact; approved device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Framework-specific lifecycle, security and performance behavior satisfies device/platform criteria.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-12
- **Control:** Review cross-platform UX, accessibility, push delivery, backgrounding and offline regression scenarios.
- **Verify:** Inspect Flutter Dart/native settings, task/listener ownership and supported release artifact; approved device tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Framework-specific lifecycle, security and performance behavior satisfies device/platform criteria.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-13
- **Control:** Flutter mounted/state guards prevent async callbacks updating disposed widgets.
- **Verify:** Review awaits and widget lifecycle tests.
- **Acceptance:** Flutter mounted/state guards prevent async callbacks updating disposed widgets.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-14
- **Control:** Dart stream subscription scopes prevent duplicate listeners after navigation.
- **Verify:** Trace subscribe/dispose and repeated navigation.
- **Acceptance:** Dart stream subscription scopes prevent duplicate listeners after navigation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-15
- **Control:** Android lifecycle-aware collection stops work outside intended lifecycle state.
- **Verify:** Inspect lifecycle scope and approved device trace.
- **Acceptance:** Android lifecycle-aware collection stops work outside intended lifecycle state.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-16
- **Control:** Kotlin coroutine supervisors define how child failure is surfaced and cleaned up.
- **Verify:** Review structured concurrency and mocked failure.
- **Acceptance:** Kotlin coroutine supervisors define how child failure is surfaced and cleaned up.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-17
- **Control:** Swift UI updates run on intended executor and long work avoids blocking the main thread.
- **Verify:** Review async boundaries and profile representative fixture.
- **Acceptance:** Swift UI updates run on intended executor and long work avoids blocking the main thread.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FLUT-18
- **Control:** Swift structured tasks cancel when their owning screen/session ends.
- **Verify:** Review task ownership and view lifecycle.
- **Acceptance:** Swift structured tasks cancel when their owning screen/session ends.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
