# BIZ — Business rules, fraud and abuse prevention

Owner prompt: fraud. References: API10, WSTG (thematic).

**Domain evidence gate:** Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.

### BIZ-01
- **Control:** Extract explicit invariants and allowed states for each critical domain workflow.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-02
- **Control:** Verify server-side enforcement of prices, taxes, fees, discount eligibility, inventory and quotas.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-03
- **Control:** Check order/payment/refund/subscription transitions cannot be skipped, repeated or reversed incorrectly.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-04
- **Control:** Verify payment state updates rely on authenticated provider-side evidence and reconciled amounts/currency.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-05
- **Control:** Review idempotency, duplicate charges/refunds, partial refunds and total refunded amount constraints.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-06
- **Control:** Validate money representation, decimal rounding, currency precision and exchange-rate timing.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-07
- **Control:** Check race conditions in credits, coupons, referrals, balances, inventory and limited-use entitlements.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-08
- **Control:** Review ownership/recipient validation for transfers, rewards, credits or high-risk resource allocation.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-09
- **Control:** Assess signup/invite/referral abuse, automated account creation, fake identities and incentive abuse defenses.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-10
- **Control:** Check chargeback/dispute handling, suspension policies and ledger reconciliation where applicable.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-11
- **Control:** Review limits for promotions, trial reuse, subscription changes, gift codes and referral payouts.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-12
- **Control:** Check auditability and approval/step-up for admin adjustments, overrides and high-risk operations.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-13
- **Control:** Verify financial/accounting history is immutable or appropriately traceable; review rounding and reconciliation.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-14
- **Control:** Review abuse-rate signals, alert triage, false positives and privacy-minimizing fraud telemetry.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-15
- **Control:** Check order fulfillment and entitlement grant/revocation consistency after cancellation, retry or provider failure.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-16
- **Control:** Verify negative, boundary, duplicate and concurrent test cases using synthetic accounts and sandbox payments.
- **Verify:** Build business state/invariant matrix; trace authoritative records and fake-provider duplicate, negative and concurrent tests.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Unauthorized/invalid transitions have no adverse business effect; approved event sequences reconcile correctly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-17
- **Control:** Discount stacking obeys mutually exclusive and maximum-value rules.
- **Verify:** Test boundary combinations with synthetic cart fixtures.
- **Acceptance:** Discount stacking obeys mutually exclusive and maximum-value rules.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-18
- **Control:** Refund currency matches settled payment currency and cannot exceed remaining refundable amount.
- **Verify:** Test partial and repeated fake-provider refunds.
- **Acceptance:** Refund currency matches settled payment currency and cannot exceed remaining refundable amount.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-19
- **Control:** A payment event's merchant/account identity matches the order's intended payee.
- **Verify:** Inspect webhook association and use mismatched synthetic account fixtures.
- **Acceptance:** A payment event's merchant/account identity matches the order's intended payee.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-20
- **Control:** Amount and currency are revalidated before fulfillment rather than trusting client-reported success.
- **Verify:** Trace authoritative settlement path; test fake mismatch.
- **Acceptance:** Amount and currency are revalidated before fulfillment rather than trusting client-reported success.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-21
- **Control:** Credit balances cannot become invalid under simultaneous spending and expiry.
- **Verify:** Use bounded synthetic concurrent requests and assert ledger invariant.
- **Acceptance:** Credit balances cannot become invalid under simultaneous spending and expiry.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-22
- **Control:** Entitlement windows handle renewal, cancellation and grace-period boundaries consistently.
- **Verify:** Test controlled clock around each transition.
- **Acceptance:** Entitlement windows handle renewal, cancellation and grace-period boundaries consistently.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-23
- **Control:** Trial eligibility uses risk-appropriate identity rules without unjustified personal data collection.
- **Verify:** Inspect trial policy, documented exceptions and synthetic repeat accounts.
- **Acceptance:** Trial eligibility uses risk-appropriate identity rules without unjustified personal data collection.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-24
- **Control:** Inventory reservation expiration releases quantities exactly once.
- **Verify:** Test expiry and simultaneous cancel/confirm using fake clock.
- **Acceptance:** Inventory reservation expiration releases quantities exactly once.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-25
- **Control:** Referral reward requires documented qualifying event and cannot duplicate on retry.
- **Verify:** Inspect attribution and repeated synthetic event.
- **Acceptance:** Referral reward requires documented qualifying event and cannot duplicate on retry.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-26
- **Control:** Gift code redemption is atomic and respects value, expiry and scope.
- **Verify:** Assert redemption invariant with synthetic code.
- **Acceptance:** Gift code redemption is atomic and respects value, expiry and scope.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-27
- **Control:** Privileged balance adjustment records before/after, reason and approving identity.
- **Verify:** Inspect audit event and synthetic admin adjustment.
- **Acceptance:** Privileged balance adjustment records before/after, reason and approving identity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-28
- **Control:** Account deletion does not erase mandatory financial evidence or retain unnecessary profile data.
- **Verify:** Compare lifecycle rules and fixture reconciliation.
- **Acceptance:** Account deletion does not erase mandatory financial evidence or retain unnecessary profile data.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-29
- **Control:** Untrusted external payment event ordering cannot revert terminal financial state improperly.
- **Verify:** Replay controlled synthetic out-of-order events.
- **Acceptance:** Untrusted external payment event ordering cannot revert terminal financial state improperly.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### BIZ-30
- **Control:** Chargeback/dispute state changes trigger defined entitlements/risk handling.
- **Verify:** Trace fake-provider transitions and expected reversal.
- **Acceptance:** Chargeback/dispute state changes trigger defined entitlements/risk handling.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
