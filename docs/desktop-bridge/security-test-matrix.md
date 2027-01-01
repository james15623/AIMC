# AIMC Desktop Bridge — Security Requirements and Test Traceability Matrix

> Status: **TEST DESIGN / NOT EXECUTED**
> Test keys in this document are **plan-local identifiers only**. They are not canonical Registry Test IDs and do not allocate canonical IDs.
> Implementation: **NOT APPROVED / NOT IMPLEMENTED**
> No PASS status is claimed.

## 1. Purpose and interpretation

This matrix links each security requirement to its threat, required control, planned negative/positive test, evidence, and acceptance condition.

The keys `DB-PLAN-REQ-xx` and `DB-PLAN-Txx` are local to this plan. They must not be entered as canonical Registry records without the approved identifier-allocation process. Existing legacy IDs remain unchanged.

A test is considered PASS only when executed against a recorded commit and environment, with expected and actual results plus retained evidence. A written case is not an executed test.

## 2. Requirements traceability

| Requirement | Security objective / threat | Required control | Planned test keys | Evidence required | Acceptance condition |
|---|---|---|---|---|---|
| DB-PLAN-REQ-01 Identity binding | Sender spoofing; agent/owner confusion | Bind agent, Human Owner, Bridge audience and task | DB-PLAN-T01, T02 | Claims, request, denial log | Mismatch denied |
| DB-PLAN-REQ-02 Delegation approval | Unapproved local action | Valid, scoped, unexpired owner approval record | T03, T04, T05 | Approval record and audit | Missing/expired/wrong-scope approval denied |
| DB-PLAN-REQ-03 Token signature | Forged token; algorithm confusion | Algorithm allowlist, key ID binding, signature verification | T06, T07, T08 | Test token fixtures, verifier output | Invalid/unknown/revoked key denied |
| DB-PLAN-REQ-04 Audience and expiry | Cross-service token reuse; stale token | Strict issuer/audience/expiry validation | T09, T10 | Claims and rejection record | Wrong audience/expired token denied |
| DB-PLAN-REQ-05 Nonce replay | Replayed request; concurrent duplicate nonce | Durable atomic nonce consumption | T11, T12, T13 | DB state, concurrent test log | Only one consume succeeds, replay denied |
| DB-PLAN-REQ-06 Task envelope | Payload tampering; schema confusion | Versioned signed envelope, strict schema and size bounds | T14, T15, T16 | Canonical bytes, digest, response | Tampered/unknown/malformed envelope denied |
| DB-PLAN-REQ-07 Task allowlist | Arbitrary command or capability escalation | Registered task types; no arbitrary shell/Python | T17, T18 | Accepted/rejected task records | Unknown task and command payload denied |
| DB-PLAN-REQ-08 Revocation race | Task starts after revocation | Atomic authorization commit point and deterministic state | T19, T20, T21 | Transaction trace, state and audit sequence | No new start after revocation commit; ambiguous outcome reconciled |
| DB-PLAN-REQ-09 Idempotency | Duplicate execution; payload substitution | Key + canonical payload digest; transactional state | T22, T23, T24 | Task rows, payload digest, audit | Same payload reuses result; different payload conflicts |
| DB-PLAN-REQ-10 Audit integrity | Audit omission, reordering, alteration | Sequenced append-only/tamper-evident records | T25, T26, T27 | Original and altered test-copy hashes | Defined tampering detected; audit failure blocks success |
| DB-PLAN-REQ-11 Loopback boundary | LAN exposure; local request spoofing | Bind loopback; Host/Origin checks plus separate process/client auth | T28, T29, T30 | Listener and connection evidence | Non-loopback bind denied; unauthenticated client denied |
| DB-PLAN-REQ-12 Filesystem boundary | Traversal, reparse-point, hard-link, TOCTOU escape | Handle-based verification and approved-root policy | T31, T32, T33, T34 | Handle identity and filesystem test logs | Out-of-scope target denied; operation uses verified handle |
| DB-PLAN-REQ-13 Process boundary | Child process escape or inherited authority | Explicit process policy; Runner disabled until verified | T35, T36 | Process tree and job-control evidence | Unapproved child/breakaway denied and cleaned up |
| DB-PLAN-REQ-14 State recovery | Crash, stale worker, false completion | Separate execution/reconciliation states; fencing/atomic commits | T37, T38, T39 | Before/after DB snapshots and recovery logs | Unknown outcome never auto-retried or falsely completed |
| DB-PLAN-REQ-15 Cost boundary | Paid fallback, hidden overage | FREE-ONLY deny policy; mock-only local test | T40, T41 | Network trace, config, billing-safe evidence | No external provider request or billable path |
| DB-PLAN-REQ-16 Change boundary | Unapproved repo or branch modification | Exact repo/branch/path allowlist and Human approval | T42, T43 | Git status, branch and diff | Main/other repo/PR/merge operations denied absent approval |

## 3. Planned test catalogue

All cases below are **NOT RUN**. Inputs must be synthetic. Test execution requires the relevant implementation and a separately approved scope.

| Test key | Scenario | Expected result |
|---|---|---|
| DB-PLAN-T01 | Agent subject does not match approved agent | Reject; no task created |
| DB-PLAN-T02 | Owner identity differs from approval record | Reject; audit denial |
| DB-PLAN-T03 | No delegation approval record | Reject; no execution |
| DB-PLAN-T04 | Requested scope exceeds approved scope | Reject; no scope expansion |
| DB-PLAN-T05 | Approval expired or revoked | Reject |
| DB-PLAN-T06 | Invalid signature | Reject |
| DB-PLAN-T07 | Unknown algorithm or algorithm/key mismatch | Reject; no downgrade |
| DB-PLAN-T08 | Unknown or revoked `kid` | Reject |
| DB-PLAN-T09 | Wrong issuer or audience | Reject |
| DB-PLAN-T10 | Expired token or malformed required claim | Reject |
| DB-PLAN-T11 | Reuse consumed nonce | Reject replay |
| DB-PLAN-T12 | Two concurrent requests consume same nonce | Exactly one may commit |
| DB-PLAN-T13 | Restart after nonce commit | Consumed nonce remains consumed |
| DB-PLAN-T14 | Signed payload changed after signing | Reject integrity mismatch |
| DB-PLAN-T15 | Unknown envelope version or task type | Reject |
| DB-PLAN-T16 | Oversized or schema-invalid body | Reject before task execution |
| DB-PLAN-T17 | Shell command or arbitrary Python task submitted | Reject |
| DB-PLAN-T18 | Caller supplies executable path or extra unapproved capability | Reject |
| DB-PLAN-T19 | Revocation commits before authorization commit point | Task must not start |
| DB-PLAN-T20 | Revocation races with a task whose start outcome is ambiguous | UNKNOWN_OUTCOME / reconciliation; no blind retry |
| DB-PLAN-T21 | Revoked key used after revocation becomes effective | Reject |
| DB-PLAN-T22 | Same idempotency key and same payload | Return existing task/result; no second execution |
| DB-PLAN-T23 | Same idempotency key and different payload | Conflict; no execution |
| DB-PLAN-T24 | Duplicate arrives while original task is running | Return existing task state |
| DB-PLAN-T25 | Audit event altered in a test copy | Integrity check detects defined alteration |
| DB-PLAN-T26 | Audit sequence/hash link missing or reordered | Integrity check fails; protected success blocked |
| DB-PLAN-T27 | Audit persistence fails during protected action | Action does not report success |
| DB-PLAN-T28 | Service attempts to bind a non-loopback interface | Startup denied |
| DB-PLAN-T29 | Host/Origin invalid | Request rejected |
| DB-PLAN-T30 | Local caller lacks valid client/process authorization | Request rejected |
| DB-PLAN-T31 | Path traversal outside approved root | Reject |
| DB-PLAN-T32 | Symlink/junction/reparse point redirects outside approved root | Reject or prove safe handle containment; no path-only pass |
| DB-PLAN-T33 | Path target changes between validation and use | Operation uses verified handle or rejects |
| DB-PLAN-T34 | Hard-link, ADS, UNC, device path, or normalization collision | Reject unless a separately tested exception exists |
| DB-PLAN-T35 | Task attempts unapproved child-process creation | Deny and audit |
| DB-PLAN-T36 | Child process attempts breakaway or survives owner termination | Deny/contain; evidence required before Runner enablement |
| DB-PLAN-T37 | Process crashes after dispatch intent but before confirmed result | UNKNOWN_OUTCOME; reconciliation required |
| DB-PLAN-T38 | Restart finds task in VERIFYING without complete verifier evidence | Must not mark COMPLETED |
| DB-PLAN-T39 | Stale worker attempts state update after lease/fencing change | Reject stale update |
| DB-PLAN-T40 | Mock test attempts provider network request | No provider client/network call; fail test if observed |
| DB-PLAN-T41 | Quota/billing state unknown or paid fallback configured | Real dispatch denied |
| DB-PLAN-T42 | Task targets main or an unapproved repository/path | Reject |
| DB-PLAN-T43 | Task attempts PR, merge, push, or release without separate approval | Reject |

## 4. Required evidence schema

Every executed test record must include:
- plan-local test key and mapped requirement;
- canonical Registry Test ID, only if formally allocated;
- repository and branch;
- exact commit SHA;
- OS, runtime, dependency versions;
- synthetic fixture identifier and configuration hash;
- preconditions and exact procedure/command;
- expected result;
- actual result;
- status: `NOT RUN`, `PASS`, `FAIL`, or `BLOCKED`;
- log/report path and SHA-256;
- timestamp and executor;
- independent reviewer, where required;
- limitations and linked defect/remediation.

Never put real tokens, private keys, passwords, or unredacted secrets in evidence.

## 5. Coverage and acceptance rules

- Every requirement in Section 2 must have at least one executed positive/negative case appropriate to its control before the relevant gate can pass.
- A single test may cover multiple requirements only when its assertions and evidence explicitly prove each one.
- Skipped, inconclusive, unavailable, or quota-blocked tests do not count as PASS.
- A model-generated summary is not test evidence.
- Static configuration review does not prove runtime enforcement.
- A local hash-chain test does not prove protection against an actor able to rewrite the entire store.
- Windows path/handle requirements cannot be accepted from POSIX-only tests.
- DeepSeek L3 remains required when the task's required_roles or risk policy requires it; quota exhaustion is recorded as pending, not substituted.

## 6. Current coverage status

| Area | Design coverage | Implementation | Execution evidence |
|---|---|---|---|
| Identity / delegation | Specified at design level | NOT IMPLEMENTED | NONE |
| Cryptographic validation | Requirements identified; choices partly open | NOT IMPLEMENTED | NONE |
| Nonce / revocation / idempotency | Requirements identified; transaction details open | NOT IMPLEMENTED | NONE |
| Task allowlist / envelope | Requirements identified | NOT IMPLEMENTED | NONE |
| Audit | Requirements identified; anchoring open | NOT IMPLEMENTED | NONE |
| Loopback / process identity | Requirements identified; process auth open | NOT IMPLEMENTED | NONE |
| Windows filesystem / process | Requirements identified; API contract open | NOT IMPLEMENTED | NONE |
| Recovery / state machines | Requirements identified; transition table open | NOT IMPLEMENTED | NONE |
| Free-only boundary | Governance documented elsewhere; Bridge runtime enforcement not evidenced | NOT IMPLEMENTED | NONE |

**Overall: TEST DESIGN ONLY. No test in this matrix has been executed or passed.**
