# Universal Software Audit Framework v1.0

A repository-ready, evidence-based technical audit framework for authorized software reviews. **665 unique control IDs across 36 domains**, 18 specialist/orchestrator/verifier prompts, structured and human-readable catalogs, offline evidence-ledger validation, scanner configuration examples, test and report templates. This is not a scanner, certification, or guarantee of finding every vulnerability.

[Українська інструкція](README.uk.md) · [Master audit protocol](MASTER-AUDIT.md) · [Catalog index](catalog/INDEX.md) · [Research](standards/SOURCES.md)

## Quick start (Python 3.9+ for offline CLI)
1. Unzip. Place this framework in `.audit-framework/` in an authorized target repository or a separate readable location. Preserve existing AGENTS.md and CLAUDE.md.
2. Run Claude Code / Codex from the target root; use [Claude Code](integrations/CLAUDE-CODE.md) or [Codex](integrations/CODEX.md) prompt. First establish scope, permissions, target commit, inventory and workflow.
3. In the framework directory, check catalog integrity: `python tools/audit.py validate-catalog`.
4. Create an audit-run directory outside the framework or as agreed; from the framework directory: `python tools/audit.py init ../audit-coverage.csv --component inventory-pending`. This creates **untested placeholder rows** only, never findings. After inventory, create a fresh ledger with real component IDs (repeat --component) or expand each control per applicable flow/environment. Replace placeholder flow IDs before assigning PASS/FAIL/NOT APPLICABLE. No overwrite.
5. Apply the specialist prompts and fill evidence, actual acceptance criteria, status and limitations. Track every catalog ID, explicitly justify irrelevant controls; each important route/workflow/tenant boundary needs coverage.
6. Validate structure: `python tools/audit.py validate-ledger ../audit-coverage.csv`. Review report metrics and perform independent verification; CLI checks fields only, never evidence truth. Use templates/reports/ and MASTER-AUDIT.md for report deliverables.

## Repository layout
- AGENTS.md / CLAUDE.md — startup guidance.
- MASTER-AUDIT.md — permissions, workflow, validation, report contract.
- agents/ — 16 roles plus orchestrator and independent reviewer.
- catalog/ — JSON and CSV canonical catalog; INDEX.md.
- checklists/ — 36 human-readable domain catalogs.
- standards/ — research notes and thematic crosswalk process.
- profiles/ — scope starter; never permission by itself.
- configs/ — optional, manual tool configuration examples; not auto-run.
- templates/tests/ — adapter/test scenarios, some runnable only after binding to target test harness.
- templates/reports/ — blank reporting templates.
- tools/ and tests/ — offline ledger utilities and self-tests.
- integrations/ — Claude Code and Codex instructions.
- .github/workflows/ — inactive CI starter, opt-in after approving pinned dependencies.

## Safety and verification
No automatic scanning, installations, remote calls, target code changes, cloud access, active testing or real transactions. Obtain explicit owner authorization and limits for each external/dynamic activity. Use synthetic data; redact evidence. Mark inaccessible or unverified scope NOT TESTED / PARTIAL. Thematic reference links do not establish compliance. Old and newly extended controls share a stable internal ID system. Cross-domain overlap is intentional where distinct layers need verification; no duplicate IDs or exact duplicate control text. Risk-specific acceptance thresholds must be agreed from target requirements.

## Release limits
No real project was audited. The included CLI/self-tests are framework validation, not security tests of a target. Tool templates require review, version pinning, approval and target integration; not all third-party tools were installed or executed. No automatic release approval or score-based assurance is implied. Source URLs were desk-researched; versions beyond explicit baselines must be checked. No publication license is specified; the repository owner should select a license before offering open-source usage rights.
