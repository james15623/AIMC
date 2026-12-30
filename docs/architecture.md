# AIMC Architecture

**Version:** 1.0  
**Status:** Design Baseline Candidate  
**Implementation Status:** Not Implemented

## 1. Project Objective

AIMC (AI Multi-Model Control Center) is a multi-provider AI orchestration platform.

Its objectives are:

- Coordinate multiple independent AI providers.
- Assign specialized roles to providers.
- Execute tasks independently or concurrently.
- Stream and preserve provider events.
- Track API usage and estimated costs.
- Manage workspace changes safely.
- Require explicit approval before applying code changes.
- Support future AI Agent planning and execution.

## 2. Technology Stack

Initial target environment:

- Operating System: Windows
- Python: 3.12+
- API Framework: FastAPI
- Database: SQLite
- Streaming: SSE / WebSocket
- Version Control: Git / GitHub
- Provider Integration: Official APIs and SDKs

## 3. Provider Architecture

### Original Provider Slots

| Provider | Role | Enabled | Verification |
|---|---|---|---|
| OpenAI | Planner / Orchestrator | Yes | Not verified |
| Anthropic | Builder | Yes | Not verified |
| Google | Reserved Provider | No | Not verified |
| DeepSeek | Verifier | No | Not verified |
| xAI | Independent Reviewer | Yes | Not verified |

### Candidate Provider

Muse is currently a candidate verifier.

Muse must not be automatically activated.

Requirements:

- Official API availability.
- Account and regional eligibility.
- Pricing verification.
- SDK or HTTP contract verification.
- Connection testing.
- Capability testing.
- Explicit user approval.

### Provider State Separation

The following states must remain independent:

- configured
- enabled
- credentials_available
- connection_verified
- capability_verified

A disabled provider must not require credentials, create a client, or receive tasks.

## 4. Main Components

### API Layer

Responsibilities:

- Receive user requests.
- Validate request parameters.
- Manage authentication.
- Expose run status and event streams.

### Orchestrator

Responsibilities:

- Create and manage runs.
- Assign tasks to providers.
- Coordinate execution.
- Collect results.
- Manage retries and cancellation.

### Provider Adapter

Responsibilities:

- Maintain independent provider clients.
- Normalize responses and errors.
- Handle streaming.
- Record usage and request identifiers.

### Budget Manager

Responsibilities:

- Reserve estimated costs.
- Track actual usage.
- Reconcile charges.
- Prevent duplicate settlement.
- Preserve uncertain charges.

### Workspace Manager

Responsibilities:

- Restrict file access to approved workspace.
- Validate paths.
- Reject unsafe links and reparse points.
- Generate change manifests.

### Runner

Responsibilities:

- Execute explicitly permitted commands.
- Enforce executable and argument allowlists.
- Apply timeouts.
- Manage process cleanup.

Runner remains disabled until its security requirements are implemented and tested.

### Release Guard

Responsibilities:

- Generate deterministic change manifests.
- Calculate SHA-256 hashes.
- Validate approval records.
- Recheck changes before applying them.

## 5. Run Lifecycle

A run may transition through:

1. created
2. validated
3. planning
4. budget_reserved
5. executing
6. collecting
7. verifying
8. awaiting_approval
9. completed
10. failed
11. cancelled
12. partially_completed

Invalid transitions must be rejected.

## 6. Independent State Machines

AIMC must maintain separate state machines for:

- Run lifecycle
- Budget reservation lease
- Provider request lifecycle
- Cost reconciliation

A single run state must not replace provider request or financial reconciliation states.

## 7. Budget and Reservation Rules

- Use SQLite BEGIN IMMEDIATE for reservation transactions.
- Use idempotency keys based on run_id, role, and attempt_id.
- Do not hold SQLite transactions while waiting for provider APIs.
- Expiration alone must not release uncertain charges.
- Missing usage must never be treated as zero.
- Late usage must be preserved and reconciled idempotently.

Lease timing parameters remain provisional pending stress testing.

## 8. Provider Request and Retry Rules

Provider request states include:

- not_sent
- dispatched
- streaming
- completed
- timed_out
- stream_broken
- parse_failed
- cancelled_client_side
- outcome_unknown

Retry rules:

- Confirmed not-sent requests may be retried.
- Ambiguous delivery must not be retried automatically.
- Provider idempotency must not be assumed.
- Every new attempt requires a new attempt_id.
- Budget availability must be rechecked before retrying.

## 9. Event Schema

Normalized provider events should contain:

- schema_version
- run_id
- seq
- attempt_id
- role
- provider
- model
- event_type
- timestamp
- request_id
- finish_reason
- usage
- error
- payload

Provider request IDs may be null when unavailable.

## 10. Usage Schema

Normalized usage fields:

- input_tokens
- output_tokens
- cached_input_tokens
- reasoning_tokens
- total_tokens
- estimated
- source
- pricing_version

Estimated usage must remain distinguishable from provider-reported usage.

## 11. Cancellation

Cancellation must:

- Stop local orchestration.
- Attempt to close active streams.
- Release resources safely.
- Preserve uncertain provider outcomes.
- Reconcile late usage when available.

Client-side cancellation does not prove that the provider stopped processing.

## 12. Checkpoints

Checkpoints should preserve:

- Run state.
- Provider attempts.
- Normalized events.
- Budget reservations.
- Reconciliation state.
- Artifact references.
- Approval records.

If an upstream artifact changes, dependent downstream results must be marked stale.

## 13. Development Phases

### Phase 0: Foundation

- Project structure.
- Configuration loading.
- Logging.
- SQLite initialization.

### Phase 1: Provider Integration

- Independent provider adapters.
- Connection verification.
- Streaming normalization.
- Error normalization.

### Phase 2: Budget Management

- Atomic reservations.
- Idempotent settlement.
- Lease recovery.
- Late usage reconciliation.

### Phase 3: Workspace Security

- Path validation.
- File access restrictions.
- Change manifest generation.

### Phase 4: Approval and Release

- Diff generation.
- SHA-256 verification.
- Approval validation.
- Controlled application.

### Phase 5: Agent Orchestration

- Multi-model planning.
- Parallel execution.
- Independent review.
- Checkpoint recovery.

## 14. Current Release Status

**NO-GO**

The architecture is a design baseline candidate.

The following remain unimplemented or unverified:

- Provider API integration.
- Windows handle-level workspace security.
- Windows Job Object process management.
- Budget concurrency and recovery tests.
- Provider usage mapping.
- Canonicalization implementation.
- Release Guard implementation.
- Full acceptance test evidence.

No implementation or production readiness is implied by this document.