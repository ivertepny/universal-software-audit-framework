# Codex integration

Codex discovers AGENTS.md guidance according to project/directory scope. Preserve the target's existing AGENTS.md and optionally add a small explicit link to the audit workflow for audit tasks. Keep the framework in .audit-framework/ or separately accessible. Explicitly read the full protocol and catalog index; a short AGENTS.md is intentionally not the full audit.

Start from the target root with normal sandbox and approval settings:

> Use .audit-framework/AGENTS.md and read .audit-framework/MASTER-AUDIT.md, catalog/INDEX.md and agents/orchestrator.md within that framework. Perform a read-only evidence-based audit of this repository, tracking every catalog control. Apply specialized role prompts and record scope, component-level results, evidence, outstanding approvals and findings. Do not modify target code. Write reports only in the agreed location. Run the local ledger validator. Do not claim that untested items passed.

Resume using the previous run's scope, ledger, findings and checkpoint. If explicitly approved by the operator and supported by your Codex version, delegate bounded disjoint components to subagents with the role prompts and separate drafts; otherwise work sequentially. Never use an unsafe sandbox bypass.
