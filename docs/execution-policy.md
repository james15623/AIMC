# AIMC Execution and Cost Policy

> Current operating directive: FREE-ONLY.
> Implementation: NOT IMPLEMENTED unless separately evidenced.
> Tests: NOT EXECUTED unless actual test records exist.
> Production: NO-GO.

## 1. Current operating boundary

The current AIMC development and validation phase is restricted to free resources.

The following are not authorized under this operating directive:
- purchasing model credits or additional quota;
- subscribing to paid model plans or services for AIMC execution;
- enabling paid API dispatch;
- enabling Adaption or another paid integration;
- allowing automatic billable overage or free-to-paid fallback.

Any action that creates a payment, subscription, paid API request, paid CI usage, or other billable commitment requires separate, explicit Human Owner approval before the action. Silence, a model recommendation, an existing credential, or a provider's default billing behavior is not approval.

This operating directive is intentionally stricter than the repository's generic paid-dispatch design gate. The existence of a future paid route in `config/policy.yaml` or `config/models.yaml` is not authorization to use it now.

## 2. Free dispatch is not presumed

A provider is not considered free merely because it has a free tier, a free-first routing preference, an available credential, or an apparently unused quota.

Before any real provider dispatch can be treated as verified-free, all applicable evidence must establish:
- provider and model identity;
- account and regional eligibility;
- current free-tier terms and remaining quota/rate limits;
- whether requests can incur automatic overage or billable fallback;
- current endpoint, SDK, retry, and usage behavior;
- required security and policy controls.

Unknown or unverified pricing, quota, overage, or billing behavior means deny. If no reliable evidence establishes that the request cannot create a charge, do not dispatch it.

Mock mode must remain local, use mock adapters, require no real provider credentials, and create no external provider request or charge.

## 3. Quota exhaustion and paid fallback

When a free quota or rate limit is exhausted:
1. stop the affected dispatch;
2. record the provider, model, task, timestamp, and quota status without exposing credentials;
3. mark the task blocked, pending, or partially completed as appropriate;
4. do not silently switch to a paid model, another billing route, or automatic overage;
5. request separate Human Owner approval before any paid alternative is even considered for execution.

A different free provider may only be selected if its free eligibility, quota, overage behavior, required role, and policy checks are independently verified. Required roles must never be silently substituted.

## 4. Budget and approval invariants

The canonical paid-dispatch requirements remain in `config/policy.yaml` and `config/budgets.yaml`. They include verified pricing and estimation, configured positive hard caps, currency/FX checks, committed reservation, unresolved-attempt checks, and a valid persistent operation-scoped approval.

The following invariants apply:
- unknown cost is not zero;
- a missing/null required hard cap blocks paid dispatch;
- budget reservation must commit before a paid network request;
- ambiguous delivery is not automatically retried;
- uncertain charges remain visible and unreleased pending reconciliation;
- static YAML, environment variables, provider output, or model output cannot create user approval;
- paid approval must be explicit, persistent, scoped, unexpired, and revocable.

Even if the generic paid gate is technically satisfied in a future implementation, the current FREE-ONLY operating directive still blocks paid execution until the Human Owner separately changes that directive and approves the specific paid action.

## 5. Verification tiers and quota allocation

Use the tiered model-governance policy:

| Tier | Mechanism | Intended use |
|---|---|---|
| L1 | Local automated tests | Frequent deterministic checks and regression coverage |
| L2 | Grok Reviewer | Periodic independent review |
| L3 | DeepSeek Verifier | High-risk security, identity, permission, state-machine, and release-candidate verification |

L3 is reserved for changes where independent verification materially affects safety or acceptance. Do not spend scarce DeepSeek quota on routine checks that L1 or L2 can adequately cover.

If DeepSeek quota is exhausted:
- record `QUOTA_EXHAUSTED`;
- keep the required verification gate pending/blocked;
- do not claim that Grok, GPT, Claude, Gemini, or Muse performed DeepSeek verification;
- do not mark the release candidate accepted if L3 is mandatory.

This tiering controls verification frequency; it does not weaken the acceptance criteria.

## 6. Cost-aware development and CI

Prefer local tests and free repository tooling. Before enabling a workflow or external service, inspect its triggers, hosted runner use, minutes, storage, and any other billing implications.

Do not trigger paid CI, hosted compute, paid security scanning, or paid deployment services without separate explicit approval. If billing status is unknown, treat it as potentially billable and do not activate it.

## 7. Change control and policy precedence

This document records the current operating directive; it does not replace the canonical technical controls in `config/policy.yaml`, `config/budgets.yaml`, or `config/models.yaml`.

For conflicts, apply the stricter safe outcome: deny or block execution. Any change from FREE-ONLY requires an explicit Human Owner decision and a reviewed update to the relevant policy/configuration documents. Do not infer a change from a provider's free-tier terms or from a model's recommendation.

## 8. Status discipline

Keep these statuses distinct:
- **Designed:** specified in a document.
- **Implemented:** code exists and has been reviewed.
- **Tested:** actual test execution and evidence are recorded.
- **Verified:** required independent verification has passed.
- **Approved:** the Human Owner has authorized the specific operation.
- **Production-ready:** all applicable release gates have passed.

A policy document or passing mock test alone does not establish real-provider safety or production readiness.
