# Optional scanner configurations

These are starter samples, not a fully installed scanner suite. Never run automatically. Review each tool's exact installed version, supported options, permissions, executable trust, outbound network/telemetry, output sensitivity and license. Use a protected local output directory; never copy raw secret values into reports. Scan authorized local files only by default. Offline advisory databases must have recorded snapshot dates. Do not fetch updates/install dependencies without separate approval. Inspect target scripts before running tests. A scanner result is NOT TESTED/PARTIAL until evaluated against the actual control and scope.

| Sample | Intended tool | Notes |
|---|---|---|
| semgrep.yml | Semgrep local rules | Deliberately narrow candidate detection; manually triage. Run only offline with local rules, disable metrics/network as supported by installed version. |
| gitleaks.toml | Gitleaks | Built-in rules; review redacted output only. Git history only if allowed. |
| bandit.yml | Bandit | Broad default checks, exclude generated/environment dirs only after inventory. |
| ruff.toml | Ruff | Selected lint checks, no --fix. |
| trivy.yaml | Trivy | Local filesystem only; requires preapproved local vulnerability DB and checks bundle. No registry/cloud or download. |
| zap-passive.yaml | ZAP automation | Example scope limited to loopback synthetic fixture; no spider/requestor/active scan. Passive wait only analyzes previously approved traffic; blank traffic is not a pass. |
| k6-local.js | k6 | Tiny synthetic fixture example; explicit local approval, no redirects and strict request/duration bounds. |
| tool-matrix.csv | Planning | Tool choices, expected data, permission and evidence obligations. |

No command here grants authorization. Review rules and choose known target paths. Prefer existing version-pinned tools of the target environment. Capture versions, exit status, scope, redacted output and failures. None of the third-party scanners was executed while creating this release.
