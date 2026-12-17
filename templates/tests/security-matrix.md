# API access and negative control tests

For each operation (route, method, field, object, export, worker, socket) build a row:
| Synthetic actor | Resource relationship | Expected result | Persisted effect | Evidence |
|---|---|---|---|---|
| Anonymous | Private | Denied per contract | None | Pending |
| Owner | Own | Allowed per policy | Intended mutation only | Pending |
| Same tenant non-owner | Other user | As specified by policy | As specified | Pending |
| Other tenant | Private | Denied | None | Pending |
| Suspended | Formerly accessible | Denied according to policy | None | Pending |
| Administrator | Approved scope | Explicit authorized operation | Audited | Pending |

Test harmless malformed data, unsupported schema fields, bounds, stale tokens, empty/invalid IDs, replay and rate-limit policy in an approved isolated harness. Use fake identities and assertions on records, fields, response, and logs (redacted). Never conduct tests against real users or services. For each case record control ID, precondition, method, expected and actual.
