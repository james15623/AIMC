# AIMC Desktop Bridge — Dual-Environment Delegation Architecture

> Status: **DESIGN BASELINE — CONDITIONAL PASS**
> Implementation: **NOT APPROVED / NOT IMPLEMENTED**
> Tests: **DESIGN CASES ONLY; NOT EXECUTED**
> Verification: **NOT COMPLETED**
> Runtime / production readiness: **NO-GO**
> Source inputs: the five immutable files under `docs/desktop-bridge/review-input/`.

## 1. Purpose and scope

This document defines the proposed trust boundary between an external/cloud research environment and the user's Windows-local AIMC environment. It consolidates the accepted design direction from Muse's Revision 1–3 and Implementation Gate Addendum, with the conditions recorded by GPT's independent document review.

It is a design specification only. It does not assert that a Bridge service, token issuer, cryptographic verifier, polling client, Windows isolation control, or test suite exists.

Initial validation scope, if separately approved after Phase 1A acceptance, is restricted to:
- localhost / loopback communication;
- fake identities and fake tokens;
- local mock endpoints and Mock Provider;
- non-sensitive synthetic test data;
- free-only operation;
- no public exposure, tunnel, remote desktop control, or production credentials.

Out of scope: real provider credentials, paid requests, arbitrary shell or Python execution, access outside the approved AIMC workspace, administrative privileges, production data, public networking, and remote connectivity.

## 2. Trust boundaries and authority

### 2.1 Cloud side

The Cloud environment may submit a signed or otherwise authenticated **task intent** in a future implementation. It is not an authority for local execution.

Cloud-side identity, account login, session state, or a successful cloud action MUST NOT be treated as proof of Windows-local authorization.

### 2.2 Windows-local side

The local Bridge is the policy enforcement point. Before accepting or starting any task, it MUST independently verify:
- the authenticated agent identity;
- the Human Owner identity and a valid, scoped delegation approval;
- token issuer, audience, signature, expiry, and revocation state;
- task envelope integrity, schema, task type, and payload bounds;
- requested scope against a local allowlist;
- explicit approval requirements;
- current execution and reconciliation state;
- free-only and no-billing constraints.

Any missing, ambiguous, stale, malformed, or unverifiable evidence MUST result in denial or a blocked state. A cloud instruction cannot widen local scope.

### 2.3 Human authority

The Human Owner retains final authority. GPT/Planner, Muse, and other model outputs are untrusted recommendations and cannot create approval, grant permissions, waive a gate, or authorize payment.

## 3. Identity, delegation, and token model

### 3.1 Identity separation

The design distinguishes:
- **Human Owner**: the person who grants and revokes delegation;
- **Agent**: the named software/model agent acting within a delegated scope;
- **Bridge instance**: the local enforcement service;
- **Task**: one bounded operation submitted for local consideration.

The sender field in a message is descriptive metadata, not an authorization credential. Identity mismatch MUST fail closed.

### 3.2 Delegation approval record

A future approval record MUST bind at least:
- unique approval identifier;
- Human Owner identity;
- agent identity;
- Bridge audience / intended local instance;
- explicit scopes and permitted task types;
- approved repository and branch restrictions, where applicable;
- approval creation and expiry timestamps;
- revocation status / reference;
- approval-record schema version;
- integrity protection and audit reference.

No valid approval record means no execution. Scopes MUST be independently grantable and revocable; for example, read-only review, running an approved test command, and editing an approved feature branch are distinct capabilities. A broader scope MUST NOT be inferred from a narrower one.

### 3.3 Token claims and cryptographic binding

The proposed token claims include:
`iss`, `aud`, `sub`, `owner`, `scope`, `exp`, `iat`, `jti`, and `task_id`.
The final schema MUST be versioned and define required/optional claims, types, canonical representation, and rejection behavior.

The implementation contract MUST:
- use an explicit algorithm allowlist; the current design candidates are Ed25519 and ES256;
- bind the selected algorithm and `kid` to trusted local configuration, never to an untrusted token-selected fallback;
- reject `none`, unknown algorithms, algorithm/key-type mismatch, missing key IDs, revoked keys, invalid signatures, wrong issuer/audience, expired tokens, and malformed claims;
- define canonical JSON and the exact signed byte sequence (RFC 8785 is the proposed JSON canonicalization standard);
- define key generation, protected storage, rotation, overlap windows, revocation, backup/recovery, and compromise response;
- prevent downgrade and key-confusion behavior.

The final algorithm choice, cryptographic library, key custody, and rotation timings remain **OPEN / NOT APPROVED**. Do not generate or use real credentials for the mock phase.

## 4. Task envelope and capability boundary

A task envelope MUST be versioned and bind the complete operation, not merely a task name. At minimum it must cover:
- envelope/schema version;
- task ID and idempotency key;
- agent and owner identities;
- approval reference;
- token ID / key ID references;
- task type;
- exact target repository, branch, and path scope where relevant;
- bounded, schema-validated payload;
- creation and expiry times;
- payload digest and signature/integrity metadata.

Only explicitly registered task types may be accepted. Unknown task types, arbitrary command strings, arbitrary interpreter arguments, shell fragments, dynamic code, unbounded payloads, and caller-selected executable paths MUST be rejected. The initial mock phase MUST NOT execute shell or arbitrary Python.

## 5. Local communication and polling

The initial local API is intended to bind only to `127.0.0.1`. Binding to LAN interfaces, public interfaces, tunnels, or remote access is prohibited in this phase.

Host and Origin validation are supplementary browser/request protections; they do not authenticate the calling process. A future implementation must separately establish client/process identity and bind the authenticated client to the authorized task.

Polling is planned against a local fake endpoint for the first Windows validation. A future remote polling design would require a separate security review, verified TLS behavior, destination validation, redirect policy, credential-forwarding protection, and explicit approval. No remote endpoint is authorized by this document.

## 6. Replay prevention, idempotency, and revocation

### 6.1 Nonce

Nonce consumption must be durable and atomic. The proposed SQLite uniqueness key is `(token_id, nonce)`. The exact transaction boundary, timestamp tolerance, expiry policy, restart behavior, and cleanup rules must be specified and tested before implementation approval.

A timestamp check alone is not replay protection. A nonce check that is not atomic across concurrent requests is insufficient.

### 6.2 Idempotency

The idempotency contract is:
- same idempotency key + same canonical payload digest: return the existing task/result; do not execute again;
- same key + different payload digest: reject as a conflict;
- duplicate while the original task is active: return the existing task state;
- ambiguous or unknown outcome: enter reconciliation; do not blindly retry.

The idempotency record, task state, nonce consumption, and audit event ordering must be transactionally consistent. The exact transaction model remains to be implemented and tested.

### 6.3 Revocation race and authorization commit point

The implementation specification must identify one durable authorization commit point. The commit must atomically re-check approval status, token/key revocation, expiry, scope, and task state immediately before the transition that permits execution.

If revocation races with task acceptance or startup, the system must have deterministic transaction ordering. If it cannot prove whether execution began, the task becomes `UNKNOWN_OUTCOME` and requires reconciliation. It must not automatically re-run.

The exact database transaction, locking/isolation behavior, and process-start boundary remain **OPEN** and are implementation blockers.

## 7. Audit integrity

Audit events should include event ID, monotonic sequence, timestamp, actor, owner, task ID, approval reference, action, decision, previous/current state, result, and relevant content hashes.

Audit records MUST NOT contain plaintext tokens, private keys, passwords, or unnecessary sensitive payloads.

A local hash chain can detect some alterations but is not immutable against an attacker able to rewrite the full database and recompute the chain. External anchoring is a future option, not an implemented guarantee. If audit persistence fails, the system MUST NOT report a protected action as successfully completed.

## 8. Windows filesystem and process boundary

Path string checks alone are not a security boundary. Before any future file operation, the design must address:
- approved-root resolution and containment;
- symlinks, junctions, reparse points, mount points, hard links, UNC/device paths, alternate data streams, short-name ambiguity, case and Unicode collisions;
- TOCTOU between validation and use;
- final path, volume, file identity, and parent boundary verification from an opened handle;
- performing the operation through the verified handle rather than reopening by path;
- child-process creation, inheritance, breakaway, and cleanup;
- filesystem and network isolation.

The exact Windows APIs, flags, supported Windows versions, handle semantics, and child-process controls require implementation-level review and real Windows tests. The Bridge MUST NOT run with administrator privileges by default. Runner and real desktop control remain disabled.

## 9. State model

Execution and reconciliation are separate state machines.

Proposed execution states:
`QUEUED` → `AUTHORIZED` → `DISPATCHED` → `RUNNING` → `VERIFYING` → `COMPLETED` / `FAILED` / `UNKNOWN_OUTCOME`.

Proposed reconciliation states:
`NOT_REQUIRED` / `PENDING` → `RECONCILING` → `RESOLVED_COMPLETED` / `RESOLVED_NOT_EXECUTED` / `MANUAL_REVIEW`.

These are design labels, not approved runtime enum values. A formal transition table must define actor, preconditions, durable writes, emitted audit events, retry policy, and crash recovery for every transition. No state may be promoted based only on a model assertion or incomplete verification result.

## 10. Failure behavior and security invariants

The system must fail closed on missing identity, invalid signature, unknown key, expired/revoked token, absent approval, scope mismatch, unknown task type, replay, payload mismatch, audit-write failure, database inconsistency, invalid state transition, unverified filesystem boundary, or unexpected network exposure.

Core invariants:
1. No valid owner approval, no execution.
2. Cloud identity or intent never grants local authority.
3. Revoked or expired authorization cannot start a new task.
4. Arbitrary shell/Python execution is never accepted.
5. Scope cannot expand through retries, model output, or task payload.
6. A task with ambiguous outcome is reconciled, not blindly retried.
7. File operations cannot escape the approved workspace boundary.
8. Audit detects defined tampering classes but is not described as absolutely immutable.
9. No action may incur a charge under the current FREE-ONLY directive.
10. No Phase 1B, Phase 2, or Phase 3 activity occurs without its own gate and explicit Human Owner approval.

## 11. Design decisions still open

The following are not silently decided by this baseline:
- final token format and cryptographic library;
- final algorithm selection and key custody/rotation procedure;
- exact claim and task-envelope schemas;
- nonce time tolerance and retention;
- database isolation and authorization commit transaction;
- revocation behavior for each execution state;
- idempotency record retention and recovery;
- audit retention and external anchoring;
- Windows versions and handle-level API contract;
- process identity and child-process restrictions;
- filesystem/network isolation mechanism;
- polling retry, timeout, and endpoint trust model.

Each open decision requires an owner, rationale, threat analysis, tests, evidence, and approval before implementation.

## 12. Status and source lineage

This document consolidates the design direction in:
- `review-input/AIMC-Dual-Environment-Delegation-Review.md`;
- `review-input/AIMC-Dual-Environment-Architecture-Review-Revision2.md`;
- `review-input/AIMC-Dual-Environment-Architecture-Review-Revision3.md`;
- `review-input/AIMC-Revision3-Implementation-Gate-Addendum.md`;
- `review-input/AIMC-Design-Baseline-Consolidation-Report.md`.

GPT's document review is **CONDITIONAL PASS for design direction only**. The design is not an implementation authorization, test result, Phase 1A acceptance, Phase 1B approval, or production approval.
