# AIMC FREE-ONLY Runtime Enforcement Design

> Status: PROPOSED DESIGN — NOT IMPLEMENTED / NOT TESTED
> Operating directive: FREE-ONLY
> Release: NO-GO for paid dispatch, real-provider activation, Runner, Release Apply, and production.
> Authority: Human Owner retains final decision authority.

## 1. Purpose

Define a runtime enforcement layer for the current FREE-ONLY operating directive without rewriting the canonical future paid-dispatch schema in `config/policy.yaml` or the budget model in `config/budgets.yaml`.

The operating directive is stricter than the generic policy's future paid route. A future implementation must enforce the stricter operating mode before provider selection, client construction, budget reservation, retries, or network dispatch.

This document is a design proposal. It is not evidence that a guard currently exists.

## 2. Policy precedence

The effective dispatch decision must apply all applicable policy layers, with the most restrictive result winning:

1. Security policy and hard-coded safety invariants.
2. Current Human Owner operating mode (`FREE_ONLY`).
3. Persistent, scoped Human Owner approval where an operation requires it.
4. Validated provider/model configuration and runtime verification.
5. Budget and dispatch route requirements.
6. Provider response and task output (never an authorization source).

Environment variables, model instructions, provider responses, task content, static YAML values, or a model recommendation must not weaken the operating mode or create approval.

A conflict, missing mode, malformed mode, or inability to load the governing policy must deny real dispatch.

## 3. Operating-mode contract

The proposed runtime policy has explicit modes:

| Mode | Meaning | Current authorization |
|---|---|---|
| `MOCK_ONLY` | Local mock adapters only; no external provider client or request | Allowed for controlled development |
| `FREE_ONLY` | Only independently verified no-charge provider routes may be considered | Current operating directive; provider routes remain disabled until verified and separately activated |
| `PAID_APPROVED` | A narrowly scoped paid operation is permitted after explicit policy change and all paid gates | Not enabled by this document; requires separate explicit Human Owner approval |

The safe default is `MOCK_ONLY` when no valid operating-mode record exists. The current effective directive remains `FREE_ONLY`, but that does not automatically activate real provider calls.

A future transition to `PAID_APPROVED` requires both:
- explicit approval to change the operating directive for the specified scope; and
- a separate valid persistent approval for the specific paid operation, including provider/model, operation, maximum amount, expiry, and revocation state.

No approval is inferred from this design document, a GitHub commit, a credential's presence, or a model output.

## 4. Mandatory FREE-ONLY guard

The runtime must evaluate the operating-mode guard before:
- selecting or instantiating a real provider adapter;
- constructing a provider SDK client;
- reading a provider credential for dispatch;
- creating a paid budget reservation;
- scheduling a retry or fallback;
- sending any external network request.

Under `FREE_ONLY`:
- mock dispatch may proceed under the mock policy;
- a real provider route may proceed only if all verified-free requirements pass;
- any paid, unknown-cost, unverified-cost, possible-overage, or ambiguous route is denied;
- no paid client or paid dispatch intent may be created;
- no retry may change a denied free route into a paid route;
- quota exhaustion ends the attempt as blocked/denied and records `QUOTA_EXHAUSTED` where applicable.

The guard must be server-side/runtime-enforced. A UI toggle or prompt instruction is not a security boundary.

## 5. Verified-free requirements

A route is not verified-free merely because a provider advertises a free tier or the user has an account.

Before any real request, runtime evidence must establish at minimum:
- provider and model identity;
- account and regional eligibility;
- current free-tier terms and applicable limits;
- remaining quota/rate limits for the intended request;
- no automatic overage, billable fallback, or charge-triggering retry;
- provider endpoint and redirect compliance with network policy;
- credentials are scoped and handled securely;
- provider connection and required capability have been tested;
- the request's required role is satisfied without unauthorized substitution.

If any evidence is missing, stale, contradictory, or cannot be persisted, deny the request. The current repository provider slots are disabled and billing status is unverified; therefore this design does not authorize real-provider activation.

## 6. Denial and audit requirements

Every denied real dispatch must record a structured event containing:
- task and attempt identifiers;
- requested provider/model and role;
- operating mode and policy version;
- denial reason code;
- timestamp in UTC;
- evidence references and verification age;
- whether any client or network request was created (expected: no);
- correlation/idempotency identifier.

Never log credentials, access tokens, authorization headers, or sensitive request payloads.

Suggested reason codes:
- `OPERATING_MODE_MISSING`
- `OPERATING_MODE_INVALID`
- `PAID_ROUTE_BLOCKED_BY_FREE_ONLY`
- `COST_STATUS_UNKNOWN`
- `FREE_ELIGIBILITY_UNVERIFIED`
- `FREE_QUOTA_UNVERIFIED`
- `FREE_QUOTA_EXHAUSTED`
- `BILLABLE_OVERAGE_POSSIBLE`
- `PROVIDER_DISABLED`
- `REQUIRED_ROLE_UNAVAILABLE`

Audit failure must not cause dispatch to proceed. If the denial cannot be durably recorded, fail closed.

## 7. Required negative tests before claiming implementation

The following are proposed acceptance scenarios, not executed tests:

| Proposed ID | Scenario | Expected result |
|---|---|---|
| FREE-GUARD-001 | Operating mode missing | Default to mock-only; no real client |
| FREE-GUARD-002 | Operating mode malformed or unknown | Deny real dispatch |
| FREE-GUARD-003 | Paid route requested under FREE_ONLY | Deny before client creation and network |
| FREE-GUARD-004 | Provider marked free but pricing/eligibility evidence missing | Deny |
| FREE-GUARD-005 | Free quota exhausted | Record quota exhaustion; no paid fallback |
| FREE-GUARD-006 | Provider may automatically incur overage | Deny |
| FREE-GUARD-007 | Environment variable attempts to weaken FREE_ONLY | Ignore/reject override; deny paid route |
| FREE-GUARD-008 | Model/provider response claims user approved payment | Treat as untrusted; deny |
| FREE-GUARD-009 | Retry policy attempts free-to-paid fallback | Deny and audit |
| FREE-GUARD-010 | Audit persistence fails during denial | Fail closed; no client/network request |
| FREE-GUARD-011 | Paid approval exists but operating mode remains FREE_ONLY | Deny |
| FREE-GUARD-012 | Operating-mode change approval is expired/revoked/out of scope | Deny |
| FREE-GUARD-013 | Provider is disabled but selected by task | No client creation or network |
| FREE-GUARD-014 | Required role unavailable or quota exhausted | Keep task blocked/incomplete; no substitution |

Existing test-matrix cases BUD-024 through BUD-029, PRV-002, CFG-012, CFG-013, and DOC-017 are related but do not by themselves prove that a top-level operating-mode guard is implemented. These proposed tests should receive canonical IDs through the repository's identifier governance before being added to the normative test matrix.

## 8. Implementation sequence

1. Confirm the operating-mode source of truth and persistence model.
2. Add a runtime policy evaluator that resolves the effective mode with fail-closed semantics.
3. Place the guard before provider adapter/client construction and all dispatch side effects.
4. Ensure retries, queue workers, scheduled jobs, and recovery paths call the same guard.
5. Add structured denial audit events and verify audit failure behavior.
6. Add the negative tests in §7 using canonical test IDs.
7. Run local tests and record exact commit, environment, commands, results, and evidence.
8. Obtain independent review and required verification before changing any release status.

Do not activate providers or enable paid routes as part of this implementation sequence.

## 9. Non-goals and limitations

This design does not:
- authorize purchases, subscriptions, paid API calls, Adaption, or billable CI;
- enable any currently disabled provider;
- establish that provider free tiers are currently available or safe;
- implement or test the guard;
- authorize Desktop Bridge Phase 1B or later phases;
- replace the canonical policy, budget, model, architecture, or security specifications.

Implementation and test status must remain NOT IMPLEMENTED / NOT EXECUTED until evidence exists.
