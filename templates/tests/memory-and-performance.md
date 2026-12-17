# Memory, resource, CPU and latency validation

| Test | Baseline | Workload | Acceptance | Evidence |
|---|---|---|---|---|
| N+1 | query counts | 1/10/100 isolated list fixtures | agreed query growth and cost | query trace |
| Memory | warm live heap / RSS | repeated bounded workflow | no unexpected persistent growth within approved objective | samples + retention path |
| Resource leaks | open handles/pool | repeated failures/cancel/disconnect | handles/connections return to expected idle budget | counters |
| Latency | response distribution | approved representative traffic | defined p95/p99/error rate | trace and percentiles |
| Stress/soak | baseline health | separately approved load/duration | resource and reliability objectives | metrics with stop conditions |

Document build, host/device, fixture, exact workload, warm-up, sample points, GC/cache stabilization, error rate and repeatability. Heap snapshots can contain secrets: restrict access and do not attach raw data. Do not claim a leak based on RSS alone. Always set request/concurrency/duration/cost ceilings and stop if exceeded. The supplied local k6 file is a tiny health fixture demonstration, not a stress or soak test.
