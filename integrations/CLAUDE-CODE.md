# Claude Code integration

Keep this framework in a separate directory or vendor it as .audit-framework/ in the target project. Start Claude Code from the target root. Ensure it may read the framework. Preserve existing CLAUDE.md; do not overwrite it. Optionally add a short instruction linking the framework for explicit audit tasks. Claude Code reads project CLAUDE.md on startup; explicit reading of the whole protocol/catalog is still necessary when auditing.

## Start prompt (adjust path)

> Read .audit-framework/AGENTS.md, MASTER-AUDIT.md, catalog/INDEX.md and agents/orchestrator.md from that directory. Audit this authorized target repository only. Start with a scope and inventory. Account for all 665 control IDs across component/flow/environment instances. Use the specialist prompts sequentially or with explicitly approved isolated subagents. Do not modify target code or use network, external systems, or dynamic tests without approval. Use synthetic data. Write coverage and reports in a fresh agreed directory. Run the framework ledger validation and report blockers, uncertainty and residual risk.

## Resume prompt

> Read the framework protocol and run scope, checkpoint, coverage CSV and findings/evidence index. Resume the next outstanding component/control rather than restarting. Keep original IDs. Reconcile evidence before marking PASS or FAIL. Return an interim report if blocked.

Do not use permission bypass flags. If the context window limits coverage, process catalog domains in batches and persist checkpoint after each batch.
