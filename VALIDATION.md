# Release validation record (framework only)

- Catalog: 665 unique control IDs, 36 domains, 665 distinct exact control texts.
- Markdown checklist IDs: matched JSON catalog exactly; local Markdown links and reference tags checked.
- Catalog validator: passed.
- Unit tests for ledger structure: 7 passed.
- Toy synthetic financial model: 2 demonstration tests passed.
- YAML and TOML: parsed successfully (syntax only; third-party scanner semantics not verified).
- Hosted CI template is inactive pending explicit setup and approved pinned dependencies.
- Third-party scanners, target application tests and live audits: NOT RUN.
- Exact duplicate IDs and text checked; semantically related controls intentionally overlap across layers. Manual review cannot guarantee semantic uniqueness or exhaustive vulnerability coverage.
