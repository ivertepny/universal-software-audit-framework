# Test-design templates

These are examples, not evidence against any actual application. Bind adapters to a reviewed test harness and synthetic fixtures, specify scope, acceptance and limits, and obtain approval before execution. Do not paste into a target source tree in audit-only mode. Executable sample tests below exercise a pure toy model only. Framework self-tests are separate in tests/.

- django-query-budget.md — N+1 and query count.
- security-matrix.md — authorization, negative cases and API contracts.
- business-invariants.py — pure synthetic example of ledger and duplicate prevention; not production code.
- concurrency-and-queues.md — state, replay, failure and deadlocks.
- memory-and-performance.md — CPU, latency, memory, handles, load and soak.
- nestjs-contract.md — DTO, guard and integration design.
- mobile-lifecycle.md — Flutter/Kotlin/Swift lifecycle and memory.
- frontend-e2e.md — React/Next.js and browser data isolation.
- aws-recovery.md — controlled cloud/recovery evidence.
