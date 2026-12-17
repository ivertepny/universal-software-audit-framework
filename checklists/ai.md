# AI — AI/LLM and agent features (if applicable)

Owner prompt: ai. References: GENAI, SSDF (thematic).

**Domain evidence gate:** Data and tool isolation, validation, budgets and human gates remain effective for untrusted input.

### AI-01
- **Control:** Identify model calls, tools, retrieval, prompt inputs and trust boundaries; treat all external content as untrusted.
- **Verify:** Trace model data, tools, retrieval and approvals; use synthetic local injection/permission boundary scenarios.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Data and tool isolation, validation, budgets and human gates remain effective for untrusted input.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AI-02
- **Control:** Review indirect/direct prompt injection defenses and separation of instructions from retrieved data.
- **Verify:** Trace model data, tools, retrieval and approvals; use synthetic local injection/permission boundary scenarios.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Data and tool isolation, validation, budgets and human gates remain effective for untrusted input.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AI-03
- **Control:** Check tool/agent privileges, allowlists and approval gates for consequential actions.
- **Verify:** Trace model data, tools, retrieval and approvals; use synthetic local injection/permission boundary scenarios.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Data and tool isolation, validation, budgets and human gates remain effective for untrusted input.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AI-04
- **Control:** Verify authorization at tool and data-access layer, not solely in prompts.
- **Verify:** Trace model data, tools, retrieval and approvals; use synthetic local injection/permission boundary scenarios.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Data and tool isolation, validation, budgets and human gates remain effective for untrusted input.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AI-05
- **Control:** Review tenant isolation of embeddings, vector indexes, retrieval results and generated output.
- **Verify:** Trace model data, tools, retrieval and approvals; use synthetic local injection/permission boundary scenarios.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Data and tool isolation, validation, budgets and human gates remain effective for untrusted input.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AI-06
- **Control:** Check secrets/PII handling in prompts, logs, training/evaluation and external provider retention policy.
- **Verify:** Trace model data, tools, retrieval and approvals; use synthetic local injection/permission boundary scenarios.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Data and tool isolation, validation, budgets and human gates remain effective for untrusted input.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AI-07
- **Control:** Review output validation, unsafe rendering/execution and untrusted generated SQL/code handling.
- **Verify:** Trace model data, tools, retrieval and approvals; use synthetic local injection/permission boundary scenarios.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Data and tool isolation, validation, budgets and human gates remain effective for untrusted input.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AI-08
- **Control:** Assess model hallucination impact, confidence handling and human review for consequential use.
- **Verify:** Trace model data, tools, retrieval and approvals; use synthetic local injection/permission boundary scenarios.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Data and tool isolation, validation, budgets and human gates remain effective for untrusted input.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AI-09
- **Control:** Check rate, token and cost budgets; review timeouts/fallbacks and runaway agent loops.
- **Verify:** Trace model data, tools, retrieval and approvals; use synthetic local injection/permission boundary scenarios.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Data and tool isolation, validation, budgets and human gates remain effective for untrusted input.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AI-10
- **Control:** Review model/version change evaluation, safety regression tests and incident monitoring.
- **Verify:** Trace model data, tools, retrieval and approvals; use synthetic local injection/permission boundary scenarios.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Data and tool isolation, validation, budgets and human gates remain effective for untrusted input.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AI-11
- **Control:** AI-generated tool parameters are independently validated against authorized schemas and scope.
- **Verify:** Inspect tool dispatch and synthetic incorrect parameter fixtures.
- **Acceptance:** AI-generated tool parameters are independently validated against authorized schemas and scope.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AI-12
- **Control:** Retrieved text cannot alter tool permissions or approval policy.
- **Verify:** Review instruction/data separation and permission enforcement.
- **Acceptance:** Retrieved text cannot alter tool permissions or approval policy.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AI-13
- **Control:** RAG retrieval filters are independently enforced for each document and tenant.
- **Verify:** Inspect query constraints and synthetic two-tenant fixture.
- **Acceptance:** RAG retrieval filters are independently enforced for each document and tenant.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AI-14
- **Control:** Model provider failures do not cause unsafe fallback to a more privileged tool.
- **Verify:** Trace fallback routes and mocked failure tests.
- **Acceptance:** Model provider failures do not cause unsafe fallback to a more privileged tool.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AI-15
- **Control:** Sensitive documents have deletion/update propagation to embeddings and derived indexes.
- **Verify:** Review ingestion/deletion lifecycle and fixture consistency.
- **Acceptance:** Sensitive documents have deletion/update propagation to embeddings and derived indexes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
