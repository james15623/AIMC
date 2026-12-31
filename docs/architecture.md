# AIMC Architecture Specification

> Version: 1.2.3 — WORKFLOW COMPLETION INTEGRITY DESIGN REVISION / NOT IMPLEMENTED / TESTS NOT EXECUTED / NO-GO
> Release decision: NO-GO for paid API dispatch, Runner, Release Apply,
> merge, or production release.

## 1. Purpose

AIMC (AI Multi-Model Control Center) coordinates independent model
providers through explicit roles, auditable execution, budget controls,
and user approval gates.

Initial scope:
- independent provider calls;
- parallel streaming;
- cancellation and timeout handling;
- persistent run and provider-request records;
- budget reservation and reconciliation;
- independent model review.

Dynamic Agent planning and autonomous code changes are later phases.

This document defines requirements. It is not evidence that any
implementation or test has passed.

## 2. Core principles

1. Default deny and fail closed.
2. Mock mode must work without real provider credentials.
3. Disabled providers must not create clients or make network requests.
4. Free-first is a provider-selection preference, not proof of free usage.
5. Unknown pricing, usage, or cost must not be treated as zero.
6. Paid dispatch requires a valid operation-scoped user approval.
7. Budget reservation must commit before network dispatch.
8. No exactly-once delivery claim is made across network boundaries.
9. Ambiguous delivery must not be automatically retried.
10. Uncertain charges must remain visible and reserved for reconciliation.
11. Model outputs, workspace files, and external documents are untrusted.
12. No automatic commit, push, merge, or production release.

## 3. Technology and deployment

Initial target:
- Windows local development;
- Python 3.12+;
- FastAPI;
- SQLite;
- provider-specific adapters;
- SSE or WebSocket, with one transport selected before implementation;
- Git and GitHub feature-branch workflow.

Default bind: 127.0.0.1.
LAN access: disabled.

AIMC_DATA_ROOT must be an absolute local path outside both the
AI-editable workspace and the Git repository.

Database, audit logs, credentials, and runtime artifacts must remain
outside the editable workspace. Startup must fail closed if path
separation cannot be verified.

## 4. Provider roles and states

| Provider | Canonical role | Initial provider status |
|---|---|---|
| OpenAI / GPT | Planner | Disabled |
| Google / Gemini | Researcher | Disabled |
| Anthropic / Claude | Builder | Disabled |
| xAI / Grok | Reviewer | Disabled |
| DeepSeek | Verifier | Disabled pending availability/access verification |
| Muse | On-demand External Strategy Advisor | Not activated; separate candidate verification |

The five fixed roles define the AIMC collaboration design, not provider
availability and not a requirement to invoke every model for every task.
The required roles for an individual task are defined exclusively by
`task.required_roles`, which is the single runtime source of truth.

A missing task-required role must block full completion or leave the task
partial/unverified. No required role may be silently skipped, downgraded,
or substituted. Provider-level configuration flags do not override
`task.required_roles`.

Muse is outside the fixed five-model execution team. It may be consulted
only when the task plan explicitly requests advisory input. Muse cannot
satisfy a Verifier requirement and is not a DeepSeek fallback.

A model's collaboration role does not grant system permissions, approve
operations, or replace user authorization.

Provider configuration and runtime verification are separate.

Static configuration:
- configured;
- enabled;
- model ID;
- role;
- provider operational status;
- task-required roles, defined only by `task.required_roles`.

Runtime evidence:
- credentials_available;
- connection_verified;
- capability_verified;
- pricing_verified;
- verification timestamp and evidence reference.

Authorization:
- stored as a persistent database approval record;
- scoped to provider, model, operation, and approved amount;
- revocable and expiring;
- never authorized by a static YAML boolean.

Muse is not an automatic DeepSeek substitute.

## 5. Components

### API
Authentication, request validation, run status, event streaming,
Host/Origin/CSRF protections, and authorization scope enforcement.

### Orchestrator
Owns Run lifecycle and task coordination. It cannot bypass the
Policy Gate or Budget Manager.

### Provider Adapter
Normalizes provider requests, streaming events, cancellation,
errors, usage, and retry behavior.

### Budget Manager
Owns hard caps, reservations, ledger entries, leases, and
reconciliation. No database transaction may remain open during
network waiting.

### Policy Gate
The single canonical authorization decision is defined in
`config/policy.yaml`. Other components provide evidence to this gate.

### Workspace Manager
Must verify Windows file handles and workspace boundaries before
permitted writes. Path normalization alone is insufficient.

### Runner
Disabled. A Windows Job Object is required before any activation.
A Job Object is process lifecycle control, not a complete OS sandbox.

### Release Guard
Disabled. Requires reproducible manifests, exact Diff binding,
approval integrity, nonce replay prevention, and recovery handling.

## 6. State machines

Every state transition must define:
- source and target states;
- preconditions;
- authorization requirement;
- atomic database operation;
- emitted event;
- failure behavior;
- restart/recovery behavior.

Illegal transitions must be rejected.

### 6.1 Run state machine

| Source | Target | Preconditions | Failure/recovery |
|---|---|---|---|
| created | validated | Input schema and authorization checks pass | Remain created or fail validation |
| validated | planning | Required configuration is valid | Fail closed on configuration error |
| planning | budget_reserved | All required reservations committed | No provider dispatch on reservation failure |
| budget_reserved | executing | Dispatch Gate passes for each real request | Preserve reservation and deny dispatch if gate fails |
| executing | collecting | At least one request has a persisted outcome | Preserve uncertain requests |
| collecting | verifying | Required outputs are persisted | Missing outputs remain explicit |
| verifying | awaiting_approval | Review complete; user decision required | Do not infer approval from model output |
| verifying | completed | Completion predicate in §6.1.1 passes for every in-scope task; no further approval/action is required | Reject transition and preserve blockers/evidence |
| verifying | partially_completed | At least one task is complete and at least one other task is failed, blocked, incomplete or unresolved | Preserve per-task and per-role outcomes |
| awaiting_approval | completed | Required user approval recorded | Reject stale or mismatched approval |
| any nonterminal | failed | Unrecoverable validated failure | Preserve reservations and audit trail |
| any nonterminal | cancelled | Cancellation accepted | Remote completion may remain unknown |
| collecting/verifying | partially_completed | Some tasks completed and others failed/unknown | Preserve per-task outcomes |

A terminal Run state does not imply that every provider charge
has been reconciled.

### 6.1.1 Task and Run completion predicate

Task completion and Run completion are separate decisions. A Run may be
marked `completed` only when every in-scope task satisfies the task
completion predicate below. A task may be marked `completed` only when
all applicable conditions are true:

1. **Required-role set is authoritative.** The exact role set is read
   from that task's `task.required_roles`. Provider configuration flags,
   provider availability, model agreement, or a planner's preference
   must not add, remove, downgrade or substitute a required role.
2. **Every required role has a result.** For every role in
   `task.required_roles`, a result for the same task and execution
   attempt exists, is schema-valid, is durably persisted, and has
   evidence/provenance sufficient to identify the role, provider/model,
   attempt, output and validation status.
3. **Required results are accepted.** Every required role result has
   an accepted terminal outcome. Missing, pending, unavailable,
   timed-out, failed, malformed, rejected or inconclusive required
   results do not satisfy completion.
4. **Required verification passes.** Every verification explicitly
   required by the task's acceptance criteria has a persisted passing
   result. A Builder output is not self-verification. A Planner summary,
   model consensus, or Reviewer opinion cannot replace an independently
   required Verifier result.
5. **Acceptance criteria pass.** Every task acceptance criterion is
   evaluated against persisted evidence and passes. An unassessed,
   ambiguous or failed criterion is not a pass.
6. **No unresolved blocker remains.** There is no outstanding required
   action, unresolved safety/policy block, unknown required execution
   outcome, unresolved required-role result, or required evidence gap.
7. **Approval gates are satisfied.** If the task or operation requires
   user approval, the exact required approval is valid, unexpired,
   unrevoked and bound to the applicable scope. Model output never
   constitutes user approval.
8. **Terminal record is durable.** The task result, role-result
   references, verification results, acceptance evaluation, blocker
   disposition and completion decision are committed before the
   completed state is published.

A task with an empty `task.required_roles` set is not automatically
accepted. It must still pass its acceptance criteria, mandatory
verification requirements, blocker checks and approval gates. The
empty set means only that no model role was required for that task.

If any required role or verification is missing or not accepted, the
task must remain blocked, incomplete or unverified, or be marked failed
when a validated unrecoverable failure applies. It must never be marked
completed merely because the available models returned outputs.

A Run may be marked `completed` only if all in-scope tasks are
completed and all Run-level acceptance criteria and required approvals
are satisfied. If some tasks are complete and others are failed,
blocked, incomplete or unresolved, use `partially_completed` where
that state is valid. If no task has completed, retain an appropriate
nonterminal/blocked state or use `failed` only under the validated
failure rule. Never convert a missing required result into success.

The required-role set must be recorded with the task execution record.
Any authorized change to that set after execution begins requires a
new task revision/attempt and an audit record; it must not rewrite the
requirements of an already-running attempt.

**Financial separation:** Run/task completion does not mean provider
charges are reconciled. Late usage and cost reconciliation continue
through the independent cost-reconciliation state machine and must not
retroactively falsify a correctly recorded task result unless the
underlying execution evidence itself is invalidated.


### 6.2 Lease state machine

| Source | Target | Preconditions | Failure/recovery |
|---|---|---|---|
| created | leased_active | Atomic lease acquisition and fencing token assignment | Competing owner denied |
| leased_active | heartbeat_stale | Heartbeat evidence exceeds configured rule | Do not release uncertain cost |
| heartbeat_stale | leased_active | Current owner proves valid lease and fencing token | Reject stale owner |
| leased_active | released | Work safely stopped and no unresolved charge remains | Preserve ledger history |
| leased_active | settled | Work and cost reconciliation complete | Append settlement entries |
| leased_active | expired_pending_audit | Expiry detected | Require recovery/adjudication |
| expired_pending_audit | settled | Reconciliation evidence is complete | Append settlement |
| expired_pending_audit | released | Positive evidence proves safe release | Audit evidence required |
| expired_pending_audit | leased_active | Recovery grants new owner and higher fencing token | Old owner cannot commit |
| created | voided | Reservation/lease creation safely rolled back | Audit rollback |

Lease TTL, heartbeat interval, missed-heartbeat count, and stale grace
remain unset until stress and recovery tests justify values.

Lease expiry alone must never release uncertain provider cost.

### 6.3 Provider Request state machine

| Source | Target | Preconditions | Failure/recovery |
|---|---|---|---|
| not_sent | dispatch_intent_recorded | Applicable free or paid Dispatch Gate passes | No network call before durable intent |
| dispatch_intent_recorded | dispatched | Adapter begins network dispatch | If delivery cannot be proven, mark outcome_unknown |
| dispatch_intent_recorded | confirmed_not_sent | Positive evidence proves no request was sent | Retry may be considered after a new gate check |
| dispatched | streaming | Response stream established | Persist events in sequence |
| dispatched | completed | Non-stream response fully received | Persist result and usage |
| streaming | completed | Stream ends with valid terminal result | Persist final event and usage |
| dispatched/streaming | timed_out | Deadline reached | Do not assume provider did not process request |
| dispatched/streaming | stream_broken | Transport stream fails | Reconcile or mark outcome_unknown |
| dispatched/streaming | cancelled_client_side | Local cancellation requested | Remote cancellation acknowledgement is separate |
| dispatched/streaming | parse_failed | Response received but parsing/validation failed | Delivery occurred; usage must be reconciled or outcome marked unknown |
| outcome_unknown | parse_failed | Reliable response evidence arrives but cannot be parsed | Preserve raw evidence safely; no assumption of zero cost |
| any ambiguous state | outcome_unknown | Delivery or provider outcome cannot be proven | No automatic retry or cost release |
| outcome_unknown | completed | Reliable provider evidence arrives | Reconcile usage idempotently |
| outcome_unknown | confirmed_not_sent | Positive non-delivery evidence is obtained | Retry requires new attempt and gate |
| outcome_unknown | manually_adjudicated | Authorized human reviews evidence | Append audit and reconciliation records |

No transition from outcome_unknown to not_sent is allowed merely
because a timeout or process restart occurred.

parse_failed means response material was received but could not be
validated. It does not prove non-delivery or zero cost. It may be
resolved only by reliable provider evidence or authorized manual
adjudication. manually_adjudicated is an audited human resolution
state, not permission to retry. expired_pending_audit belongs only
to the Lease state machine and is never a Provider Request state.

### 6.4 Cost reconciliation state machine

Cost observations (estimated, reported_usage, derived_cost) are
evidence types, not reconciliation lifecycle states. The lifecycle
states below are the canonical values also listed in
config/budgets.yaml.

| Source | Target | Preconditions | Failure/recovery |
|---|---|---|---|
| reserved_estimated | reconciled_reported | Provider usage verified, mapped, and applied once | Duplicate receipt returns existing result |
| reserved_estimated | reconciled_derived | Verified usage and pricing calculation available | Preserve calculation evidence and label as derived |
| reserved_estimated | unknown_unreconciled | Delivery or cost cannot be confirmed | Keep uncertainty visible; do not release reservation |
| unknown_unreconciled | partially_reconciled | Only part of usage/cost is verified | Keep unresolved remainder |
| unknown_unreconciled | reconciled_reported | Complete provider usage later verified | Append idempotent adjustment |
| partially_reconciled | reconciled_reported | Remaining usage verified | Append adjustment |
| partially_reconciled | reconciled_derived | Remaining cost derived under verified rules | Append adjustment |
| reconciled_reported | refunded_adjusted | Verified refund or correction evidence | Append compensating entry |
| reconciled_derived | refunded_adjusted | Verified refund or correction evidence | Append compensating entry |

Ledger entries are append-only. Corrections never overwrite original
financial records. Missing usage is not zero.

### 6.5 Release Approval state machine

| Source | Target | Preconditions | Failure/recovery |
|---|---|---|---|
| draft | generated | Base SHA and workspace snapshot available | Reject incomplete manifest |
| generated | awaiting_approval | Manifest and Diff hashes persisted | Any input change invalidates review |
| awaiting_approval | approved | Authorized user approves exact scope and hashes | Approval is operation-scoped |
| awaiting_approval | rejected | User rejects the exact change | No apply |
| approved | applying | Recomputed hashes match; approval valid; nonce atomically consumed | Any mismatch denies apply |
| approved | expired | Expiration reached before apply | New review required |
| approved | revoked | Approval revoked before apply | Deny apply |
| applying | applied | All operations complete and verified | Persist result evidence |
| applying | partially_applied | Failure occurs after some operations | Stop; create recovery journal |
| partially_applied | recovered | Explicit recovery procedure completes | Record every recovery action |
| partially_applied | manually_adjudicated | Authorized human resolves state | No silent continuation |

A consumed nonce cannot be reused. Approval TTL, signature format,
and key storage/rotation remain pending implementation and review.
Release Apply remains disabled.

## 7. Database model and invariants

Required logical records:

- runs
- provider_requests
- run_events
- budget_reservations
- usage_events
- ledger_entries
- reconciliation_records
- lease_records
- approval_records
- release_manifests
- nonce_consumptions
- recovery_journals

Required constraints and indexes:

1. Unique reservation identity:
   `(run_id, logical_task_id, attempt_id)`.
2. Unique dispatch identity:
   `dispatch_id`.
3. Unique provider usage identity when provider supplies stable IDs.
4. Deterministic fingerprint plus fingerprint version when provider
   usage IDs are unavailable.
5. Internal idempotency keys are AIMC-only unless an adapter has
   verified official Provider support for an idempotency header.
6. Fingerprint canonicalization fixes field order, missing/null
   semantics, decimal number representation, Unicode normalization,
   and an allowlisted versioned metadata set.
7. Missing Provider request IDs are linked through internal dispatch_id;
   unrelated events with null identifiers must never be merged.
5. Unique event sequence:
   `(run_id, sequence_number)`.
6. At most one unresolved attempt for a logical task, enforced by a
   database partial unique constraint or equivalent transactional
   mechanism.
7. Nonce consumption must be atomic and unique.
8. Ledger entries are append-only.
9. Lease ownership commits must validate the current fencing token.
10. Foreign keys must be enabled and verified at startup.

A process-local mutex is not sufficient for multi-process correctness.

### 7.1 Financial invariants

- Paid dispatch requires all hard caps to be configured and valid.
- Verified-free dispatch does not require paid hard caps, but must prove
  free eligibility, remaining quota, and no billable overage or fallback.
- Null cap means deny for paid dispatch.
- Reservation commits before every paid network dispatch.
- No network wait occurs inside a database transaction.
- Unknown cost is never zero.
- Expiration does not release uncertain cost.
- Every retry receives a new attempt ID and dispatch ID.
- An unresolved prior attempt blocks automatic retry.
- Duplicate usage receipt cannot create a second charge.
- All corrections are append-only and reference the original entry.
- Ledger amounts use decimal arithmetic or integer minor units, never
  binary floating-point accumulation.
- Refunds/corrections append compensating entries; originals are immutable.
- Overruns preserve the original reservation and append an adjustment.

### 7.2 Fencing invariant

Every lease acquisition or takeover increments a monotonically
increasing fencing token.

Every state-changing commit by a lease owner must validate that token.
A stale worker with an older token cannot update authoritative state.

## 8. Canonical Dispatch Gate

`config/policy.yaml` is the single canonical definition.

The canonical policy defines two mutually exclusive real-dispatch routes.

Verified-free route consumes evidence for provider configuration and
runtime verification, secure credentials, model capability, verified
free eligibility, remaining quota/rate limits, no billable overage or
automatic paid fallback, endpoint validation, and required security
controls. It does not require paid caps, a paid reservation, or paid
operation approval.

Paid route additionally requires verified pricing and estimation,
all positive hard caps, TWD accounting or verified FX, a committed
reservation, no unresolved prior attempt, and persistent operation-
scoped approval.

Unknown or unverified pricing is denied. Free quota exhaustion stops
dispatch; it never silently switches to paid service. Both routes are
evaluated before network dispatch and fail closed on missing evidence.

## 9. Provider Adapter contract

Each adapter must expose equivalent behavior:

- validate_configuration()
- verify_connection()
- verify_capabilities()
- estimate_cost()
- create_request()
- stream_events()
- cancel_request()
- normalize_usage()
- classify_error()
- close()

The interface must also define:
- request and response schemas;
- model identifier;
- SDK/HTTP contract version;
- timeout semantics;
- retry ownership;
- cancellation acknowledgement;
- provider request ID handling;
- usage source and pricing version;
- normalized error codes;
- finish reason;
- rate-limit metadata such as Retry-After when verified.

Automatic SDK retries must be disabled or verified before real dispatch.
Provider-specific behavior must not be guessed.

## 10. Normalized event schema

Every persisted event includes:

- event_id
- run_id
- sequence_number
- event_type
- occurred_at
- provider
- logical_task_id
- attempt_id
- dispatch_id
- payload_schema_version
- payload
- correlation_id

Provider-specific request IDs may be null.

Events are persisted before publication. Sequence numbers are
monotonic per Run. Event payloads must not contain credentials or
unredacted secrets.

Replay and checkpoint updates must be atomic. Replay gaps must be
detectable. Checkpoints must be invalidated when their dependencies
change.

## 11. Mock Adapter contract

Mock mode must not create provider clients or perform provider network
requests.

Mock adapters must support deterministic:
- successful completion;
- streaming chunks;
- delayed response;
- timeout;
- stream break;
- malformed response;
- missing usage;
- duplicate usage receipt;
- cancellation;
- ambiguous outcome;
- late usage;
- provider error and rate-limit simulation.

Fault injection must be seedable and recorded in the test evidence.

Mock usage and costs must be isolated from the real financial ledger.
Mock results must never be presented as provider-verified behavior.

## 12. SQLite and recovery

Financial operations require atomic transactions and unique
constraints. BEGIN IMMEDIATE is the proposed transaction mode.

Busy timeout, retry count, backoff values, journal mode, synchronous
mode, connection ownership, foreign-key settings, and async event-loop
strategy remain unset or pending verification. No numeric SQLite
contention values are approved until stress, crash-recovery, and
multi-process tests provide evidence.

Required tests:
- lock contention;
- concurrent reservations;
- transaction rollback;
- crash before/after dispatch intent;
- restart with unresolved request;
- duplicate usage receipt;
- multi-process fencing;
- reconciliation recovery.

Do not hold a transaction open while waiting for network I/O.

## 13. Streaming and cancellation

Events must be durably persisted before publication.

Distinguish:
- user cancellation request;
- local stream closure;
- provider cancellation request;
- provider cancellation acknowledgement;
- uncertain remote completion.

Client disconnect does not prove provider execution stopped.

SSE or WebSocket must be selected before implementation and must
support authenticated reconnect and durable event replay.

## 14. Delivery phases

| Phase | Scope | Gate |
|---|---|---|
| 0 | Structure, config validation, logging, SQLite, Mock only | No real calls |
| 1 | Budget ledger, reservations, leases, state persistence | Budget and recovery tests pass |
| 2 | Provider adapters and normalized streaming | Mock first; real API requires separate approval |
| 3 | Workspace boundary and Windows handle verification | Windows security tests pass |
| 4 | Release Guard and exact-Diff approval | Replay, tamper, and recovery tests pass |
| 5 | Runner prototype | Disabled until process tests pass |
| 6 | Agent orchestration and cross-review | Prior gates satisfied |

## 15. Current NO-GO status

The following remain NO-GO:
- paid API dispatch;
- Runner activation;
- Release Apply;
- automatic commit, push, or merge;
- production release.

Phase 0 Mock-only development may proceed after its own
implementation and test plan are approved.

## 16. Open decisions

The following values or behaviors must not be invented:

- hard budget caps and warning thresholds;
- provider prices and free-tier limits;
- FX source and rounding rule;
- Lease TTL and heartbeat values;
- approval TTL and signature/key lifecycle;
- SQLite journal/synchronous/connection settings;
- audit retention period;
- provider SDK versions and usage mappings;
- SSE versus WebSocket selection;
- supported Windows versions and verified handle-operation contract.

Each decision requires an owner, evidence, and explicit approval
where it changes user cost or security posture.
