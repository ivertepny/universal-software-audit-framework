# COST — Capacity and cost efficiency

Owner prompt: performance. References: AWS-WA (thematic).

**Domain evidence gate:** Resource and cost controls align with documented objectives; estimates distinguished from measured spend.

### COST-01
- **Control:** Review usage/cost data when authorized and distinguish measured cost from estimates.
- **Verify:** Inspect authorized cost and utilization snapshots plus configuration; document workload assumptions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Resource and cost controls align with documented objectives; estimates distinguished from measured spend.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### COST-02
- **Control:** Assess oversized/undersized compute, DB, cache and storage resources against utilization.
- **Verify:** Inspect authorized cost and utilization snapshots plus configuration; document workload assumptions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Resource and cost controls align with documented objectives; estimates distinguished from measured spend.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### COST-03
- **Control:** Review scale-out limits, autoscaling rules, idle services and unused resources.
- **Verify:** Inspect authorized cost and utilization snapshots plus configuration; document workload assumptions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Resource and cost controls align with documented objectives; estimates distinguished from measured spend.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### COST-04
- **Control:** Check excessive database queries, network egress, redundant integrations and chatty clients.
- **Verify:** Inspect authorized cost and utilization snapshots plus configuration; document workload assumptions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Resource and cost controls align with documented objectives; estimates distinguished from measured spend.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### COST-05
- **Control:** Assess log/metric/tracing volume, retention and high-cardinality cost.
- **Verify:** Inspect authorized cost and utilization snapshots plus configuration; document workload assumptions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Resource and cost controls align with documented objectives; estimates distinguished from measured spend.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### COST-06
- **Control:** Review file/object lifecycle, storage tiers and cross-region transfer.
- **Verify:** Inspect authorized cost and utilization snapshots plus configuration; document workload assumptions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Resource and cost controls align with documented objectives; estimates distinguished from measured spend.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### COST-07
- **Control:** Check per-tenant usage limits, abuse-related compute cost and budget alerts.
- **Verify:** Inspect authorized cost and utilization snapshots plus configuration; document workload assumptions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Resource and cost controls align with documented objectives; estimates distinguished from measured spend.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### COST-08
- **Control:** Review batch processing, cache strategies and expensive recurring jobs.
- **Verify:** Inspect authorized cost and utilization snapshots plus configuration; document workload assumptions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Resource and cost controls align with documented objectives; estimates distinguished from measured spend.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### COST-09
- **Control:** Quantify potential improvements using documented assumptions; avoid compromising security/reliability for nominal savings.
- **Verify:** Inspect authorized cost and utilization snapshots plus configuration; document workload assumptions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Resource and cost controls align with documented objectives; estimates distinguished from measured spend.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### COST-10
- **Control:** Review capacity forecasts, cost attribution and ownership for growth.
- **Verify:** Inspect authorized cost and utilization snapshots plus configuration; document workload assumptions.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Resource and cost controls align with documented objectives; estimates distinguished from measured spend.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### COST-11
- **Control:** Resource cost attribution distinguishes shared spend from individual tenant usage where needed.
- **Verify:** Review tags/accounting assumptions and cost snapshots.
- **Acceptance:** Resource cost attribution distinguishes shared spend from individual tenant usage where needed.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### COST-12
- **Control:** Scheduled jobs are timed and batched to avoid redundant full-dataset processing.
- **Verify:** Inspect schedule and incremental work design.
- **Acceptance:** Scheduled jobs are timed and batched to avoid redundant full-dataset processing.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### COST-13
- **Control:** High-cardinality metrics have controlled label dimensions.
- **Verify:** Review metric definitions and cardinality observations.
- **Acceptance:** High-cardinality metrics have controlled label dimensions.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
