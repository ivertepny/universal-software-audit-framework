# Django / DRF query-budget adapter (SQL-01, SQL-02)

**Prerequisites:** reviewed local integration harness, disposable fixture DB, fake integrations, approved execution. Create fixtures outside capture context. Adapt the illustrative pseudocode below; do not run without an actual adapter and confirmed DB.

```python
# Pseudocode: implement endpoint_request, seed_fixture and query_budget in target harness.
from django.db import connection
from django.test.utils import CaptureQueriesContext

counts = {}
for size in (1, 10, 100):
    seed_fixture(size=size)  # synthetic, isolated; no writes to real databases
    with CaptureQueriesContext(connection) as captured:
        response = endpoint_request()
        assert response.status_code == 200
        assert_response_contains_expected_items(response, size)
    counts[size] = len(captured)
    assert counts[size] <= query_budget(size)
assert counts[100] - counts[10] <= documented_growth_budget
```

Record role, fixture shape, page size, DB version, SQL fingerprints (not values), query count, plan evidence and elapsed time. Inspect serializer methods, nested object access and prefetch. A constant count is not proof of speed; record plan and memory separately. No EXPLAIN ANALYZE against production or without approved isolated execution.
