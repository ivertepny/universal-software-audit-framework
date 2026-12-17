# Stack routing (starting points, not exclusions)

| Stack | Start with |
|---|---|
| Python / Django / DRF | PY, AUTH, ACCESS, API, INPUT, DATA, SQL, TRANS, MEM |
| Node.js / NestJS | NODE, API, AUTH, ACCESS, INPUT, PERF, MEM, TRANS |
| PostgreSQL | DATA, SQL, TRANS, DR |
| Redis / Celery | CACHE, QUEUE, PY, TRANS, SRE |
| React / Next.js | WEB, AUTH, ACCESS, SESS, API, PERF, PRIV |
| Flutter / Android / Kotlin / iOS | MOBSEC, MOBPERF, FLUT, API, AUTH, PRIV |
| AWS / Docker / Kubernetes / Terraform | AWS, CONTAINER, CI, SUPPLY, OBS, DR, COST |
| Financial / e-commerce / subscriptions | BIZ, TRANS, AUTH, ACCESS, DATA, QUEUE |
| AI/LLM | AI, INPUT, AUTH, ACCESS, PRIV, COST |
| All systems | INV, ORPHAN, ARCH, QA, SECRET, SRE, OBS, SUPPLY, CI as applicable |

Account for every catalog ID even when a technology is not present. Only mark NOT APPLICABLE with a scoped rationale; never use stack routing to silently drop controls.
