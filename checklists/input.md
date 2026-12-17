# INPUT — Untrusted inputs and execution boundaries

Owner prompt: security. References: ASVS, WSTG, CWE (thematic).

**Domain evidence gate:** Input handling and sink-specific safety rules hold across relevant encodings, errors and boundaries.

### INPUT-01
- **Control:** Trace API, form, file, message, CLI, header, URL, cookie and third-party input to sensitive sinks.
- **Verify:** Trace every relevant untrusted input to sinks; review framework/library configuration and harmless synthetic rejection cases.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Input handling and sink-specific safety rules hold across relevant encodings, errors and boundaries.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-02
- **Control:** Review query construction for parameterization and safe dynamic identifiers, including raw SQL, NoSQL and search queries.
- **Verify:** Trace every relevant untrusted input to sinks; review framework/library configuration and harmless synthetic rejection cases.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Input handling and sink-specific safety rules hold across relevant encodings, errors and boundaries.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-03
- **Control:** Verify shell/process invocation separates trusted commands and validated arguments; avoid shell interpolation.
- **Verify:** Trace every relevant untrusted input to sinks; review framework/library configuration and harmless synthetic rejection cases.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Input handling and sink-specific safety rules hold across relevant encodings, errors and boundaries.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-04
- **Control:** Assess output encoding and dangerous HTML/JS/template rendering paths, including rich text.
- **Verify:** Trace every relevant untrusted input to sinks; review framework/library configuration and harmless synthetic rejection cases.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Input handling and sink-specific safety rules hold across relevant encodings, errors and boundaries.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-05
- **Control:** Review template engines, expression evaluation and deserialization of untrusted data.
- **Verify:** Trace every relevant untrusted input to sinks; review framework/library configuration and harmless synthetic rejection cases.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Input handling and sink-specific safety rules hold across relevant encodings, errors and boundaries.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-06
- **Control:** Check XML/external entity restrictions and safe parser configuration where applicable.
- **Verify:** Trace every relevant untrusted input to sinks; review framework/library configuration and harmless synthetic rejection cases.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Input handling and sink-specific safety rules hold across relevant encodings, errors and boundaries.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-07
- **Control:** Validate URLs and outbound destination policies; check server-side request restrictions and internal service protection.
- **Verify:** Trace every relevant untrusted input to sinks; review framework/library configuration and harmless synthetic rejection cases.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Input handling and sink-specific safety rules hold across relevant encodings, errors and boundaries.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-08
- **Control:** Verify normalization, canonicalization, encoding, identifier validation, numeric bounds and Unicode handling.
- **Verify:** Trace every relevant untrusted input to sinks; review framework/library configuration and harmless synthetic rejection cases.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Input handling and sink-specific safety rules hold across relevant encodings, errors and boundaries.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-09
- **Control:** Assess path handling, archive extraction and filesystem access boundaries.
- **Verify:** Trace every relevant untrusted input to sinks; review framework/library configuration and harmless synthetic rejection cases.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Input handling and sink-specific safety rules hold across relevant encodings, errors and boundaries.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-10
- **Control:** Review regex, parser complexity and expensive operations for resource-exhaustion risks.
- **Verify:** Trace every relevant untrusted input to sinks; review framework/library configuration and harmless synthetic rejection cases.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Input handling and sink-specific safety rules hold across relevant encodings, errors and boundaries.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-11
- **Control:** Check error responses do not disclose stack traces, secrets, queries, file paths or sensitive internals.
- **Verify:** Trace every relevant untrusted input to sinks; review framework/library configuration and harmless synthetic rejection cases.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Input handling and sink-specific safety rules hold across relevant encodings, errors and boundaries.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-12
- **Control:** Verify safe redirect and link construction; avoid untrusted HTML injection and arbitrary destinations.
- **Verify:** Trace every relevant untrusted input to sinks; review framework/library configuration and harmless synthetic rejection cases.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Input handling and sink-specific safety rules hold across relevant encodings, errors and boundaries.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-13
- **Control:** All monetary and quantity inputs reject non-finite numeric values, out-of-range values and unintended precision.
- **Verify:** Review parsing/validation and assert synthetic numeric boundaries.
- **Acceptance:** All monetary and quantity inputs reject non-finite numeric values, out-of-range values and unintended precision.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-14
- **Control:** Input length is measured after relevant decoding/normalization where limits depend on stored size.
- **Verify:** Inspect order of transformations and add Unicode boundary fixtures.
- **Acceptance:** Input length is measured after relevant decoding/normalization where limits depend on stored size.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-15
- **Control:** Duplicate or conflicting structured input fields resolve deterministically or are rejected.
- **Verify:** Review parser behavior and use harmless duplicate-key fixture.
- **Acceptance:** Duplicate or conflicting structured input fields resolve deterministically or are rejected.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-16
- **Control:** Security-sensitive enum values reject unknown values instead of selecting permissive defaults.
- **Verify:** Inspect enum conversion and test unknown value.
- **Acceptance:** Security-sensitive enum values reject unknown values instead of selecting permissive defaults.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-17
- **Control:** User-provided markup is sanitized according to actual rendering context, not a single generic filter.
- **Verify:** Trace rich-text rendering locations and verify representative benign sanitizer fixtures.
- **Acceptance:** User-provided markup is sanitized according to actual rendering context, not a single generic filter.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-18
- **Control:** CSV exports neutralize spreadsheet formula interpretation for user-controlled cells where applicable.
- **Verify:** Inspect export encoder and open synthetic fixture in a controlled test.
- **Acceptance:** CSV exports neutralize spreadsheet formula interpretation for user-controlled cells where applicable.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-19
- **Control:** Internationalized domain or hostname comparisons use a documented canonical representation.
- **Verify:** Inspect hostname allowlist normalization and boundary fixtures.
- **Acceptance:** Internationalized domain or hostname comparisons use a documented canonical representation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-20
- **Control:** Untrusted map/object keys cannot overwrite configuration or inherited properties.
- **Verify:** Review object merge operations and test synthetic reserved-key cases.
- **Acceptance:** Untrusted map/object keys cannot overwrite configuration or inherited properties.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-21
- **Control:** Deserialization rejects unexpected types or executable object constructors in untrusted contexts.
- **Verify:** Review safe parser settings and synthetic type mismatch tests.
- **Acceptance:** Deserialization rejects unexpected types or executable object constructors in untrusted contexts.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-22
- **Control:** XML input processing denies unnecessary external resource resolution.
- **Verify:** Inspect parser flags and safe fixtures representing unsupported constructs.
- **Acceptance:** XML input processing denies unnecessary external resource resolution.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-23
- **Control:** A request's content type and body encoding must match declared parsing policy.
- **Verify:** Inspect dispatch and local invalid format fixture.
- **Acceptance:** A request's content type and body encoding must match declared parsing policy.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-24
- **Control:** Regex use on user input respects resource limits and avoids pathological complexity.
- **Verify:** Review pattern characteristics and bounded local tests.
- **Acceptance:** Regex use on user input respects resource limits and avoids pathological complexity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-25
- **Control:** Web redirects validate final destination after parsing against allowed destinations.
- **Verify:** Inspect canonicalization and trusted allowlist comparison.
- **Acceptance:** Web redirects validate final destination after parsing against allowed destinations.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### INPUT-26
- **Control:** URL fetch utilities recheck destination policy across redirects and DNS changes where relevant.
- **Verify:** Review client implementation and isolated mocked resolver test.
- **Acceptance:** URL fetch utilities recheck destination policy across redirects and DNS changes where relevant.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
