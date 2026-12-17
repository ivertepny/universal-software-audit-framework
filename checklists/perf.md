# PERF — Backend application performance

Owner prompt: performance. References: AWS-WA, SRE (thematic).

**Domain evidence gate:** Measured behavior meets agreed objective and resource budget without unjustified regressions; otherwise report gap.

### PERF-01
- **Control:** Identify latency-sensitive user journeys and service-level objectives; measure p50/p95/p99 only with a defined workload.
- **Verify:** Review call paths and resource bounds; profile approved workloads with baseline, throughput, errors and latency.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured behavior meets agreed objective and resource budget without unjustified regressions; otherwise report gap.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-02
- **Control:** Review blocking I/O on async/event-loop paths, sync calls in async code and thread-pool saturation.
- **Verify:** Review call paths and resource bounds; profile approved workloads with baseline, throughput, errors and latency.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured behavior meets agreed objective and resource budget without unjustified regressions; otherwise report gap.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-03
- **Control:** Assess algorithmic and data-structure complexity under realistic and extreme inputs.
- **Verify:** Review call paths and resource bounds; profile approved workloads with baseline, throughput, errors and latency.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured behavior meets agreed objective and resource budget without unjustified regressions; otherwise report gap.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-04
- **Control:** Check repeated serialization/deserialization, overfetching and redundant network/DB calls.
- **Verify:** Review call paths and resource bounds; profile approved workloads with baseline, throughput, errors and latency.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured behavior meets agreed objective and resource budget without unjustified regressions; otherwise report gap.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-05
- **Control:** Review timeouts, batching, concurrency limits and backpressure for external calls.
- **Verify:** Review call paths and resource bounds; profile approved workloads with baseline, throughput, errors and latency.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured behavior meets agreed objective and resource budget without unjustified regressions; otherwise report gap.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-06
- **Control:** Assess CPU-intensive loops, excessive parsing, compression and synchronous computation.
- **Verify:** Review call paths and resource bounds; profile approved workloads with baseline, throughput, errors and latency.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured behavior meets agreed objective and resource budget without unjustified regressions; otherwise report gap.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-07
- **Control:** Review unnecessary large object materialization, copies, buffering and streaming opportunities.
- **Verify:** Review call paths and resource bounds; profile approved workloads with baseline, throughput, errors and latency.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured behavior meets agreed objective and resource budget without unjustified regressions; otherwise report gap.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-08
- **Control:** Check cold start, initialization, lazy processing and startup dependencies.
- **Verify:** Review call paths and resource bounds; profile approved workloads with baseline, throughput, errors and latency.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured behavior meets agreed objective and resource budget without unjustified regressions; otherwise report gap.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-09
- **Control:** Assess API payload sizes, compression trade-offs, cache headers and bandwidth consumption.
- **Verify:** Review call paths and resource bounds; profile approved workloads with baseline, throughput, errors and latency.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured behavior meets agreed objective and resource budget without unjustified regressions; otherwise report gap.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-10
- **Control:** Measure throughput, error rate and tail latency under representative approved load; compare to requirements.
- **Verify:** Review call paths and resource bounds; profile approved workloads with baseline, throughput, errors and latency.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured behavior meets agreed objective and resource budget without unjustified regressions; otherwise report gap.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-11
- **Control:** Review degradation on bursts, slow dependencies and sustained traffic; establish a safe stop condition.
- **Verify:** Review call paths and resource bounds; profile approved workloads with baseline, throughput, errors and latency.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured behavior meets agreed objective and resource budget without unjustified regressions; otherwise report gap.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-12
- **Control:** Compare capacity estimates, CPU/memory/queue saturation and scaling limits against actual usage.
- **Verify:** Review call paths and resource bounds; profile approved workloads with baseline, throughput, errors and latency.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Measured behavior meets agreed objective and resource budget without unjustified regressions; otherwise report gap.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-13
- **Control:** Async request handlers bound concurrent fan-out to downstream dependencies.
- **Verify:** Inspect task creation and controlled workload saturation.
- **Acceptance:** Async request handlers bound concurrent fan-out to downstream dependencies.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-14
- **Control:** Repeated authorization lookups do not cause redundant remote calls on critical paths.
- **Verify:** Trace request and compare invocation count.
- **Acceptance:** Repeated authorization lookups do not cause redundant remote calls on critical paths.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-15
- **Control:** Streaming responses apply backpressure and do not buffer all output.
- **Verify:** Inspect stream chain and approved local bounded workload.
- **Acceptance:** Streaming responses apply backpressure and do not buffer all output.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-16
- **Control:** Large JSON serialization has payload limits and avoids blocking business-critical paths.
- **Verify:** Review maximum payload policy and isolate profile.
- **Acceptance:** Large JSON serialization has payload limits and avoids blocking business-critical paths.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-17
- **Control:** Connection reuse avoids needless handshake overhead without unsafe sharing of credentials.
- **Verify:** Inspect client pools and lifecycle.
- **Acceptance:** Connection reuse avoids needless handshake overhead without unsafe sharing of credentials.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-18
- **Control:** Performance benchmark separates application latency from upstream and DB latency.
- **Verify:** Review trace breakdown and objective assumptions.
- **Acceptance:** Performance benchmark separates application latency from upstream and DB latency.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-19
- **Control:** Cache cold-start behavior is bounded by documented capacity expectations.
- **Verify:** Review startup workload and approved cold-start measurement.
- **Acceptance:** Cache cold-start behavior is bounded by documented capacity expectations.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PERF-20
- **Control:** CPU/parallelism settings align with container quotas instead of host CPU count.
- **Verify:** Compare worker and deployment configuration.
- **Acceptance:** CPU/parallelism settings align with container quotas instead of host CPU count.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
