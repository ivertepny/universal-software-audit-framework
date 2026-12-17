# NestJS / Node integration and contract template

Use a reviewed local testing module with synthetic auth/provider adapters and disposable DB. Instantiate the app with its actual guard/validation/middleware config. For each endpoint send valid and rejected DTO fixtures, assert unknown/extra/nullable field policy, role/tenant resource visibility, side effects, error shape, and timeouts using mocked downstream. Example test adapter (pseudocode):
```typescript
it('rejects cross-tenant read', async () => {
  const fixtures = await seedSyntheticTenants();
  const response = await requestLocalApp(fixtures.tenantAIdentity)
    .get(fixtures.tenantBResourcePath);
  expect([403, 404]).toContain(response.status); // use exact actual contract
  expect(noPrivateFields(response.body)).toBe(true);
});
```
For transaction tests verify rollback across nested repository calls; for event loop/profile use approved local measured workload. Do not install dependencies or execute target tests blindly.
