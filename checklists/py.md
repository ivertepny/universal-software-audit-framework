# PY — Python, Django, DRF and Celery specifics

Owner prompt: backend. References: DJANGO, CELERY, SSDF (thematic).

**Domain evidence gate:** Applicable Python framework controls are supported by precise config/source and regression evidence.

### PY-01
- **Control:** Review Django production settings (DEBUG, allowed hosts, trusted origins, secure cookies, proxy trust and security middleware).
- **Verify:** Inspect Django/DRF middleware, ORM, task settings and Python code; approved framework-specific fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Python framework controls are supported by precise config/source and regression evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-02
- **Control:** Verify DRF permission/authentication classes and object permissions across viewsets, custom actions and queryset filtering.
- **Verify:** Inspect Django/DRF middleware, ORM, task settings and Python code; approved framework-specific fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Python framework controls are supported by precise config/source and regression evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-03
- **Control:** Check serializer writable/read-only fields, nested write behavior and sensitive field exposure.
- **Verify:** Inspect Django/DRF middleware, ORM, task settings and Python code; approved framework-specific fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Python framework controls are supported by precise config/source and regression evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-04
- **Control:** Review Django ORM select_related/prefetch_related, annotate, values and iterator use with request/serialization query-count tests.
- **Verify:** Inspect Django/DRF middleware, ORM, task settings and Python code; approved framework-specific fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Python framework controls are supported by precise config/source and regression evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-05
- **Control:** Assess raw SQL, dynamic QuerySet construction, custom managers and bypass of tenant filters.
- **Verify:** Inspect Django/DRF middleware, ORM, task settings and Python code; approved framework-specific fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Python framework controls are supported by precise config/source and regression evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-06
- **Control:** Review transaction.atomic boundaries, select_for_update when justified and transaction.on_commit for dispatch.
- **Verify:** Inspect Django/DRF middleware, ORM, task settings and Python code; approved framework-specific fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Python framework controls are supported by precise config/source and regression evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-07
- **Control:** Check Django signals and side effects for hidden queries, duplication, ordering and unintended recursion.
- **Verify:** Inspect Django/DRF middleware, ORM, task settings and Python code; approved framework-specific fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Python framework controls are supported by precise config/source and regression evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-08
- **Control:** Assess async/sync boundary behavior, blocking calls, process/thread safety and connection lifecycle.
- **Verify:** Inspect Django/DRF middleware, ORM, task settings and Python code; approved framework-specific fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Python framework controls are supported by precise config/source and regression evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-09
- **Control:** Review Python unsafe deserialization, subprocess use, YAML/parser configuration and dynamic execution.
- **Verify:** Inspect Django/DRF middleware, ORM, task settings and Python code; approved framework-specific fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Python framework controls are supported by precise config/source and regression evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-10
- **Control:** Review Celery task serializer, acks, retries, visibility/timeouts, worker concurrency, result expiry and broker policy.
- **Verify:** Inspect Django/DRF middleware, ORM, task settings and Python code; approved framework-specific fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Python framework controls are supported by precise config/source and regression evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-11
- **Control:** Inspect Python memory profiling candidates using approved tracemalloc/Memray and resource ownership patterns.
- **Verify:** Inspect Django/DRF middleware, ORM, task settings and Python code; approved framework-specific fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Python framework controls are supported by precise config/source and regression evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-12
- **Control:** Review dependency lock/requirements and package constraints, secret configuration and environment switching.
- **Verify:** Inspect Django/DRF middleware, ORM, task settings and Python code; approved framework-specific fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Applicable Python framework controls are supported by precise config/source and regression evidence.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-13
- **Control:** Django QuerySet evaluation is not accidentally triggered multiple times by logging/truthiness or serializers.
- **Verify:** Trace materialization and query count with synthetic fixture.
- **Acceptance:** Django QuerySet evaluation is not accidentally triggered multiple times by logging/truthiness or serializers.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-14
- **Control:** DRF custom action applies object-level checks after resource retrieval.
- **Verify:** Review ViewSet custom methods and missing role fixture.
- **Acceptance:** DRF custom action applies object-level checks after resource retrieval.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-15
- **Control:** Django middleware/exception handlers do not expose sensitive debug payloads under production settings.
- **Verify:** Compare settings and approved error response.
- **Acceptance:** Django middleware/exception handlers do not expose sensitive debug payloads under production settings.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-16
- **Control:** Django model clean/save assumptions are backed by constraints or validation paths for bulk writes.
- **Verify:** Review bulk operations and fixture invalid state.
- **Acceptance:** Django model clean/save assumptions are backed by constraints or validation paths for bulk writes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-17
- **Control:** Celery tasks do not carry raw credentials or unnecessary personal data in messages/results.
- **Verify:** Inspect argument creation and sanitized broker schema.
- **Acceptance:** Celery tasks do not carry raw credentials or unnecessary personal data in messages/results.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### PY-18
- **Control:** Django file storage backend uses explicit ACL/visibility and cache policy.
- **Verify:** Inspect storage configuration and signed URL handler.
- **Acceptance:** Django file storage backend uses explicit ACL/visibility and cache policy.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
