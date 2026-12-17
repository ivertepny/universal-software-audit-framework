# ACCESS — Authorization, tenancy and privilege

Owner prompt: security. References: ASVS, API10, WSTG (thematic).

**Domain evidence gate:** All relevant authorized actions work; unauthorized roles, objects, fields and tenants are denied without exposure or mutation.

### ACCESS-01
- **Control:** Enumerate authorization for every route, resolver, resource operation, admin action and background job.
- **Verify:** Trace route-to-storage authorization; use a synthetic role/tenant/ownership matrix and verify denied operations have no side effects.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant authorized actions work; unauthorized roles, objects, fields and tenants are denied without exposure or mutation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-02
- **Control:** Verify object-level authorization on read/write/delete/list/export operations using synthetic roles and tenant fixtures.
- **Verify:** Trace route-to-storage authorization; use a synthetic role/tenant/ownership matrix and verify denied operations have no side effects.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant authorized actions work; unauthorized roles, objects, fields and tenants are denied without exposure or mutation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-03
- **Control:** Check function-level roles and permission checks, including admin-only actions and indirect calls.
- **Verify:** Trace route-to-storage authorization; use a synthetic role/tenant/ownership matrix and verify denied operations have no side effects.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant authorized actions work; unauthorized roles, objects, fields and tenants are denied without exposure or mutation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-04
- **Control:** Review tenant filtering and ownership validation before any data access; include nested objects and bulk operations.
- **Verify:** Trace route-to-storage authorization; use a synthetic role/tenant/ownership matrix and verify denied operations have no side effects.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant authorized actions work; unauthorized roles, objects, fields and tenants are denied without exposure or mutation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-05
- **Control:** Verify field-level read/write permissions for sensitive properties and prevention of overposting or mass assignment.
- **Verify:** Trace route-to-storage authorization; use a synthetic role/tenant/ownership matrix and verify denied operations have no side effects.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant authorized actions work; unauthorized roles, objects, fields and tenants are denied without exposure or mutation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-06
- **Control:** Review default-deny policies for missing role, ownership, tenant, policy metadata or authentication state.
- **Verify:** Trace route-to-storage authorization; use a synthetic role/tenant/ownership matrix and verify denied operations have no side effects.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant authorized actions work; unauthorized roles, objects, fields and tenants are denied without exposure or mutation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-07
- **Control:** Check authorization for indirect object references, file IDs, job IDs, report IDs and signed links.
- **Verify:** Trace route-to-storage authorization; use a synthetic role/tenant/ownership matrix and verify denied operations have no side effects.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant authorized actions work; unauthorized roles, objects, fields and tenants are denied without exposure or mutation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-08
- **Control:** Evaluate cross-tenant leakage through search, filters, counts, cache keys, analytics, logs and errors.
- **Verify:** Trace route-to-storage authorization; use a synthetic role/tenant/ownership matrix and verify denied operations have no side effects.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant authorized actions work; unauthorized roles, objects, fields and tenants are denied without exposure or mutation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-09
- **Control:** Verify privilege changes, invites, role assignments and delegated access require explicit permission.
- **Verify:** Trace route-to-storage authorization; use a synthetic role/tenant/ownership matrix and verify denied operations have no side effects.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant authorized actions work; unauthorized roles, objects, fields and tenants are denied without exposure or mutation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-10
- **Control:** Review authorization on WebSocket subscriptions, GraphQL resolvers and server-sent events.
- **Verify:** Trace route-to-storage authorization; use a synthetic role/tenant/ownership matrix and verify denied operations have no side effects.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant authorized actions work; unauthorized roles, objects, fields and tenants are denied without exposure or mutation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-11
- **Control:** Check business authorization remains server-side and is not dependent on client UI hiding controls.
- **Verify:** Trace route-to-storage authorization; use a synthetic role/tenant/ownership matrix and verify denied operations have no side effects.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant authorized actions work; unauthorized roles, objects, fields and tenants are denied without exposure or mutation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-12
- **Control:** Verify audit trail, approval controls and separation of duties for privileged and irreversible actions.
- **Verify:** Trace route-to-storage authorization; use a synthetic role/tenant/ownership matrix and verify denied operations have no side effects.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: All relevant authorized actions work; unauthorized roles, objects, fields and tenants are denied without exposure or mutation.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-13
- **Control:** Bulk authorization checks apply independently to every requested item with atomicity semantics documented.
- **Verify:** Inspect bulk operations and test mixed authorized/unauthorized fixture IDs.
- **Acceptance:** Bulk authorization checks apply independently to every requested item with atomicity semantics documented.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-14
- **Control:** A nested child identifier is verified to belong to the requested parent and tenant.
- **Verify:** Inspect relation predicates and test mismatched synthetic parent/child IDs.
- **Acceptance:** A nested child identifier is verified to belong to the requested parent and tenant.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-15
- **Control:** Search suggestions and autocomplete do not leak inaccessible names or metadata.
- **Verify:** Inspect search authorization and compare result sets for two roles.
- **Acceptance:** Search suggestions and autocomplete do not leak inaccessible names or metadata.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-16
- **Control:** Export jobs enforce permissions at generation and retrieval, including role changes mid-job.
- **Verify:** Review worker and download auth; test revoked synthetic roles.
- **Acceptance:** Export jobs enforce permissions at generation and retrieval, including role changes mid-job.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-17
- **Control:** Admin impersonation is authorized, time-bounded, visible in audit events and cannot expand beyond policy.
- **Verify:** Inspect delegated session creation and expiry.
- **Acceptance:** Admin impersonation is authorized, time-bounded, visible in audit events and cannot expand beyond policy.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-18
- **Control:** External partner access is restricted to contracted organizations, operations and resource scopes.
- **Verify:** Review mapping of partner identities to policy and test unrelated synthetic scopes.
- **Acceptance:** External partner access is restricted to contracted organizations, operations and resource scopes.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-19
- **Control:** A default anonymous or unknown role cannot fall through to elevated permissions.
- **Verify:** Inspect decision tables and test missing/unknown role values.
- **Acceptance:** A default anonymous or unknown role cannot fall through to elevated permissions.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### ACCESS-20
- **Control:** Policy changes propagate to distributed authorization caches within defined bounds.
- **Verify:** Compare policy versioning and approved propagation test observations.
- **Acceptance:** Policy changes propagate to distributed authorization caches within defined bounds.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
