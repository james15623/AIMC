# AIMC Architecture Specification

> Version: 1.1 — DRAFT / NOT APPROVED / NOT IMPLEMENTED  
> Release decision: NO-GO for real provider spend, Runner, Release Apply, merge, or production release.

## 1. Purpose

AIMC coordinates independent model providers through explicit roles, auditable execution, budget reservations, and approval gates. Initial scope is reliable independent calls, parallel streaming, cancellation, persistence, and cross-review. Dynamic agent planning and autonomous code changes are later phases.

This is a design baseline, not evidence that controls are implemented or tested. Pending or provisional controls block the affected capability.

## 2. Principles

- Default deny; fail closed when security or budget state is incomplete.
- Disabled providers do not block Mock-mode development.
- Paid dispatch requires explicit user authorization, verified provider capability, configured hard caps, and committed reservation.
- No exactly-once delivery claim across a network boundary.
- Uncertain provider outcomes and charges are preserved for reconciliation.
- Model output and external documents are untrusted data.
- No automatic commit, push, merge, or production release.
- Approval applies only to the exact reviewed change set.

## 3. Technology and deployment

Initial target: Windows local development, Python 3.12+, FastAPI, SQLite, provider-specific adapters, SSE or WebSocket streaming, and Git/GitHub. Default bind is 127.0.0.1; LAN access is disabled. Database, audit data, and credentials must be outside the AI-editable workspace. Example relative paths must be resolved against a documented application data root before implementation.

## 4. Provider roles and states

| Provider | Intended role | Initial status |
|---|---|---|
| OpenAI / GPT | Planner and orchestrator | Disabled |
| Anthropic / Claude | Builder | Disabled |
| Google / Gemini | Reserved provider; manual review may occur outside AIMC | Disabled |
| DeepSeek | Verifier | Disabled pending availability/access verification |
| xAI / Grok | Independent reviewer | Disabled |
| Muse | Candidate verifier only | Not accepted as official API provider |

Distinct states: configured, enabled, credentials_available, connection_verified, capability_verified, real_api_approved. Do not collapse them into one boolean.

Disabled providers must not require credentials, instantiate real clients, accept tasks, or make network requests. Mock mode uses role-mapped Mock adapters and does not require real providers to be enabled. Missing providers block real execution only when their role is required for that execution.

Muse is not an automatic DeepSeek substitute. Acceptance requires official API availability, account/region eligibility, pricing, SDK/HTTP contract, credential handling, connection and capability tests, budget integration, and explicit user approval.

## 5. Components

- API: authenticated requests, schema validation, run status, streaming, Host/Origin/CSRF protections.
- Orchestrator: Run lifecycle, role/provider selection, request coordination, event persistence; cannot bypass policy or Budget Manager.
- Provider adapters: normalize requests, streaming, cancellation, errors, retries, and usage. Record SDK/contract versions. Disable or verify SDK retries before real dispatch.
- Budget Manager: hard caps, reservations, leases, usage ledger, reconciliation. Reserve before dispatch; never hold DB transactions during network waits.
- Workspace Manager: verified workspace boundary. Path normalization alone is insufficient on Windows; verify opened handle identity.
- Runner: disabled. Future activation requires process lifecycle controls; Job Object is not a complete OS sandbox.
- Release Guard: canonical manifest and Diff, approval bound to base commit and hashes; not implemented.

## 6. Separate state machines

Run, Budget/Lease, Provider Request, Reconciliation, and Release Approval are independent. Every transition must define source, target, preconditions, authorization, atomic DB operation, event, failure behavior, and restart recovery. Illegal transitions are rejected.

Run lifecycle vocabulary: created, validated, planning, budget_reserved, executing, collecting, verifying, awaiting_approval, completed, failed, cancelled, partially_completed. A full transition table is required before implementation.

Provider request states: not_sent, dispatch_intent_recorded, dispatched, streaming, completed, timed_out, stream_broken, parse_failed, cancelled_client_side, outcome_unknown. Persist dispatch intent before network dispatch. Crash after intent with delivery unknown defaults to outcome_unknown. Ambiguous delivery is not automatically retried. Exactly-once delivery is not claimed.

Lease expiry alone must not release uncertain cost. Timing remains unset until concurrency, heartbeat, and crash-recovery tests justify it.

Reconciliation states include estimated, reported_usage, derived_cost, unknown_unreconciled, partially_reconciled, and refunded_adjusted. Missing usage is not zero. Uncertain charges are not released. Late usage is appended idempotently; ledger history is not overwritten.

## 7. Budget and dispatch contract

Required hard caps: per_run, daily, monthly. All must be configured as valid positive values before paid dispatch; null or invalid means deny. No default cap is invented.

Cross-currency dispatch is blocked until a verified timestamped FX snapshot and deterministic rounding rule exist. Every logical task, attempt, dispatch, reservation, and usage event has a distinct identity. DB schema and uniqueness semantics must prevent duplicate reservation and duplicate usage application.

Dispatch sequence:
1. Validate authorization and provider state.
2. Validate hard caps and FX.
3. Estimate worst-case exposure with a verified estimator and maximum output.
4. Atomically reserve budget.
5. Persist dispatch intent.
6. Dispatch through adapter with verified retry behavior.
7. Persist stream and terminal outcomes.
8. Reconcile usage or preserve outcome_unknown.
9. Append corrections; do not mutate ledger history.

## 8. Usage and estimation

Normalized usage supports input/output tokens, cached input, cache writes, reasoning tokens, other billable units, provider request/usage IDs, reported/derived cost, currency, pricing version, model, SDK version, and source. Mappings require official documentation and verification date. Unknown fields are not zero. Estimation is not actual usage. Chinese token estimation and reserve multipliers require empirical validation; unverified estimation blocks real dispatch.

## 9. SQLite

Financial operations require atomic transactions and unique constraints. Baseline proposes BEGIN IMMEDIATE and bounded lock handling. Journal mode, synchronous mode, foreign keys, connection ownership, event-loop behavior, and retry semantics remain pending. Test contention, crash, and commit failure.

## 10. Events, streaming, checkpoints, cancellation

Events require monotonic per-run sequence numbers and durable persistence before publication. Reconnect semantics and replay gaps must be defined. Checkpoint and event cursor updates are atomic. Invalidate checkpoints when dependencies change. Distinguish user cancellation, provider cancellation acknowledgement, local stream closure, and uncertain remote completion. Client disconnect does not prove provider execution stopped.

## 11. Startup and configuration

Policy is authoritative. Mock mode starts without real credentials. Disabled providers are not instantiated. Enabled provider missing credentials or model ID blocks real execution. Validate configuration before serving. Runtime secrets, database, audit logs, and generated artifacts are not committed. Implement and test exact config precedence and path resolution.

## 12. Delivery phases

| Phase | Scope | Gate |
|---|---|---|
| 0 | Structure, config schema, logging, SQLite, Mock only | No real calls |
| 1 | Budget ledger, reservation, Lease, state persistence | Budget/state tests pass |
| 2 | Provider adapters and normalized streaming | Mock first; real APIs only after explicit approval |
| 3 | Workspace boundary and Windows handle verification | Security tests pass |
| 4 | Release Guard and exact-Diff approval | Replay/tamper tests pass |
| 5 | Runner prototype | Disabled until process tests pass |
| 6 | Agent orchestration and cross-review | Prior gates satisfied |

## 13. NO-GO

No paid API while caps, FX, estimator, provider mappings, reservation, or recovery are incomplete. No Runner while process containment is unimplemented. No Release Apply, automatic commit/push/merge, or production release while approval integrity is unimplemented.

## 14. Open decisions

Close transition tables and invariants; DB schema/idempotency; Lease timing; FX source/rounding; provider usage mapping and SDK versions; Windows hard-link/handle policy; canonicalization vectors; admin token lifecycle; approval signature keys; event replay/checkpoint invalidation; path resolution; and quantitative acceptance thresholds.
