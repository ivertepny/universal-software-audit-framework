# MEM — Memory, handles and resource leaks

Owner prompt: performance. References: SRE, FLUTTER (thematic).

**Domain evidence gate:** No persistent unexpected growth or unreleased resources within measured scenario; thresholds/workload documented.

### MEM-01
- **Control:** Trace object lifetime, references, caches, timers, event subscriptions and background task ownership.
- **Verify:** Trace lifecycle ownership and cleanup; bounded repeat/soak with baseline and settling periods plus retention evidence.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No persistent unexpected growth or unreleased resources within measured scenario; thresholds/workload documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-02
- **Control:** Review memory growth from global collections, unbounded queues, caches and request accumulation.
- **Verify:** Trace lifecycle ownership and cleanup; bounded repeat/soak with baseline and settling periods plus retention evidence.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No persistent unexpected growth or unreleased resources within measured scenario; thresholds/workload documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-03
- **Control:** Verify closure/disposal of file descriptors, sessions, sockets, DB connections and streams in success/failure paths.
- **Verify:** Trace lifecycle ownership and cleanup; bounded repeat/soak with baseline and settling periods plus retention evidence.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No persistent unexpected growth or unreleased resources within measured scenario; thresholds/workload documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-04
- **Control:** Inspect resource cleanup on cancellation, exceptions, timeouts, disconnect and shutdown.
- **Verify:** Trace lifecycle ownership and cleanup; bounded repeat/soak with baseline and settling periods plus retention evidence.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No persistent unexpected growth or unreleased resources within measured scenario; thresholds/workload documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-05
- **Control:** Check retained closures, callbacks, listeners, coroutine/task references and lifecycle-bound contexts.
- **Verify:** Trace lifecycle ownership and cleanup; bounded repeat/soak with baseline and settling periods plus retention evidence.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No persistent unexpected growth or unreleased resources within measured scenario; thresholds/workload documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-06
- **Control:** Evaluate large payloads and decompression against memory limits; prefer bounded streaming.
- **Verify:** Trace lifecycle ownership and cleanup; bounded repeat/soak with baseline and settling periods plus retention evidence.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No persistent unexpected growth or unreleased resources within measured scenario; thresholds/workload documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-07
- **Control:** Review container memory limits, GC behavior, OOM handling and worker recycling as applicable.
- **Verify:** Trace lifecycle ownership and cleanup; bounded repeat/soak with baseline and settling periods plus retention evidence.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No persistent unexpected growth or unreleased resources within measured scenario; thresholds/workload documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-08
- **Control:** In approved local profiling, compare memory/handle counts before/after repeated operations and after settling.
- **Verify:** Trace lifecycle ownership and cleanup; bounded repeat/soak with baseline and settling periods plus retention evidence.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No persistent unexpected growth or unreleased resources within measured scenario; thresholds/workload documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-09
- **Control:** Use soak-test data and heap/retention evidence to distinguish expected caching or GC patterns from a true leak.
- **Verify:** Trace lifecycle ownership and cleanup; bounded repeat/soak with baseline and settling periods plus retention evidence.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No persistent unexpected growth or unreleased resources within measured scenario; thresholds/workload documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-10
- **Control:** Record ownership/retention paths, observed growth rate, workload and reproduction; do not infer leak solely from high memory.
- **Verify:** Trace lifecycle ownership and cleanup; bounded repeat/soak with baseline and settling periods plus retention evidence.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: No persistent unexpected growth or unreleased resources within measured scenario; thresholds/workload documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-11
- **Control:** Heap snapshot/profiler outputs are considered sensitive and have protected retention.
- **Verify:** Review profiling plan and evidence redaction.
- **Acceptance:** Heap snapshot/profiler outputs are considered sensitive and have protected retention.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-12
- **Control:** Background task cancellation clears timers and retained request context.
- **Verify:** Trace task ownership and repeat synthetic cancellation.
- **Acceptance:** Background task cancellation clears timers and retained request context.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-13
- **Control:** Repeated failed requests do not accumulate file descriptors or client sessions.
- **Verify:** Measure before/after approved bounded failure loop.
- **Acceptance:** Repeated failed requests do not accumulate file descriptors or client sessions.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-14
- **Control:** Connection cleanup occurs even when a streaming client disconnects early.
- **Verify:** Inspect finally/cancellation path and controlled disconnect.
- **Acceptance:** Connection cleanup occurs even when a streaming client disconnects early.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-15
- **Control:** Large in-memory queue has byte as well as item limits when messages vary widely.
- **Verify:** Inspect producer/consumer limits and boundary fixtures.
- **Acceptance:** Large in-memory queue has byte as well as item limits when messages vary widely.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-16
- **Control:** Process-level memory metrics distinguish RSS, live heap and external/native buffers.
- **Verify:** Review profiling method and observed metric labels.
- **Acceptance:** Process-level memory metrics distinguish RSS, live heap and external/native buffers.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### MEM-17
- **Control:** Cache occupancy converges after its maximum entries/TTL policy under repeated use.
- **Verify:** Inspect bounds and approved bounded churn test.
- **Acceptance:** Cache occupancy converges after its maximum entries/TTL policy under repeated use.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
