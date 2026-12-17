# Research notes and sources

Desk research: 2026-12-17. This original framework synthesizes public guidance; it does not redistribute standards, tool code or copyrighted checklists. Reference IDs in the catalog are thematic tags, not a normative crosswalk. Obtain the official versioned documents and map exact requirements during an engagement. Links/versions may change; verify before using. No third-party tool/plugin or standard has been independently security-audited here.

| Tag | Reference / upstream | Role in framework |
|---|---|---|
| ASVS | [OWASP ASVS](https://asvs.owasp.org/) — 5.0.0 (published 2025-05-30) | Baseline web/app requirements; choose assurance objectives and map exact versioned requirements separately. |
| WSTG | [OWASP WSTG](https://wstg.owasp.org/), [upstream checklist](https://github.com/OWASP/wstg/tree/master/checklists) — stable 4.2 baseline; latest is evolving | Testing methods and evidence; version-link scenarios; distinguish requirements from tests. |
| API10 | [OWASP API Security 2023](https://api-security.owasp.org/editions/2023/en/0x11-t10/) | Risk awareness, especially object/property/function access, resource limits, sensitive flows and integration safety; not exhaustive. |
| MAS | [MASVS, MASWE, MASTG](https://mas.owasp.org/), [MASVS repository](https://github.com/OWASP/masvs) | Mobile requirements, weakness taxonomy and test guidance; match version/profile and artifact/platform. |
| SSDF | [NIST SP 800-218 v1.1 final](https://csrc.nist.gov/pubs/sp/800/218/final), [SSDF publications](https://csrc.nist.gov/projects/ssdf/publications) | Development lifecycle and supply chain governance; 1.2 draft noted separately, not adopted as final. |
| SAMM | [OWASP SAMM](https://owasp.org/projects/samm) | Security assurance maturity, ownership, iterative improvement; not equivalent to vulnerability test coverage. |
| AWS-WA | [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/) | Six pillars: operational excellence, security, reliability, performance efficiency, cost optimization and sustainability. |
| SRE | [Google SRE books](https://sre.google/books/) | SLOs, monitoring, production readiness, resilience and incident/operational review. |
| CWE | [MITRE CWE](https://cwe.mitre.org/) | Weakness classification; verify exact ID and relevance for individual findings. |
| SLSA | [SLSA specification](https://slsa.dev/) | Build integrity/provenance; verify track and version before asserting compliance. |
| CVSS | [FIRST CVSS](https://www.first.org/cvss/) | Optional vulnerability severity vectors with version and metric assumptions. |
| WCAG | [W3C WCAG](https://www.w3.org/WAI/standards-guidelines/wcag/) | Accessibility reference, map chosen version/level; not a legal compliance assessment. |
| GENAI | [OWASP GenAI Security](https://genai.owasp.org/) | LLM/agent risk and tool/data trust boundaries. |
| PG | [PostgreSQL docs](https://www.postgresql.org/docs/) | Constraints, isolation, indexes, query plans, monitoring; match DB major version. |
| DJANGO | [Django docs](https://docs.djangoproject.com/), [DRF docs](https://www.django-rest-framework.org/) | ORM/query counts, security settings and authorization. |
| CELERY | [Celery docs](https://docs.celeryq.dev/) | Task lifecycle, retries and reliability. |
| REDIS | [Redis docs](https://redis.io/docs/latest/) | Cache, TTL, eviction, queues, locking and resource budgets. |
| NEST | [NestJS docs](https://docs.nestjs.com/) | Controllers, guards, validation, DI and testing. |
| NEXT | [Next.js docs](https://nextjs.org/docs) | Server/client data boundaries and caching. |
| FLUTTER | [Flutter performance](https://docs.flutter.dev/perf) | Lifecycle and performance profiling. |
| ANDROID | [Android developer docs](https://developer.android.com/) | Platform permissions, lifecycle, profiling and release security. |
| APPLE | [Apple developer documentation](https://developer.apple.com/documentation/) | Entitlements, platform security, lifecycle, profiling. |
| TOB | [Trail of Bits Skills](https://github.com/trailofbits/skills), [audit context building](https://trailofbits.com/skills/audit-context-building/) | Prioritize context collection, differential/variant reviews and independent verification; adopt workflow concept, not copied plugin. |
| MOBSF | [MobSF](https://github.com/MobSF/Mobile-Security-Framework-MobSF) | Static artifact analysis and separately authorized dynamic mobile tests. Treat tool alerts as clues. |
| ZAP | [ZAP automation framework](https://www.zaproxy.org/docs/automate/automation-framework/), [passive scanner](https://www.zaproxy.org/docs/desktop/addons/passive-scanner/) | Passive analysis of approved traffic; active spider/scans require authorization. |
| PROWLER | [Prowler](https://github.com/prowler-cloud/prowler) | Cloud security assessments, only with approved least-privilege read-only access. |
| CLAUDE | [Claude Code documentation](https://code.claude.com/docs/en/how-claude-code-works) | Project contextual guidance and explicit workflow. |
| CODEX | [Codex AGENTS.md guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | Project-scoped instructions, explicit protocol loading. |

## Upstream comparison

ASVS and MASVS are requirement-oriented; WSTG and MASTG supply test-oriented guidance. API Top 10 is risk-oriented rather than a complete verification standard. SAMM and SSDF concern organizational practices across the lifecycle. AWS Well-Architected and SRE broaden scope to production operation and architecture. Trail of Bits emphasizes investigation and validation workflows; MobSF, ZAP, and Prowler offer specific automated analysis modes but cannot establish full coverage. This framework combines these perspectives with project-specific data integrity, business invariant, performance and reliability checks.

Other candidate tool documentation (reference links; configurations are starter templates, not verified against every version): [Semgrep](https://semgrep.dev/docs/), [Gitleaks](https://github.com/gitleaks/gitleaks), [Bandit](https://bandit.readthedocs.io/), [Trivy](https://trivy.dev/), [k6](https://grafana.com/docs/k6/), [Hypothesis](https://hypothesis.readthedocs.io/), [Schemathesis](https://schemathesis.readthedocs.io/).
