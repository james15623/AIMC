# AIMC Desktop Bridge — Implementation Gate and Acceptance Addendum

> Status: **DESIGN ONLY / IMPLEMENTATION NOT APPROVED**
> Tests: **REQUIRED CASES IDENTIFIED; NOT EXECUTED**
> Phase 1A: **NOT ACCEPTED**
> Phase 1B: **NOT EXECUTED**
> Production: **NO-GO**

## 1. Purpose

This document converts the dual-environment architecture into explicit gates. A design review pass does not authorize implementation. A written test plan does not mean tests exist or passed. A Phase 1A acceptance does not automatically authorize Phase 1B.

## 2. Current authorization boundary

Currently permitted within the existing project authorization:
- documentation review and documentation-only updates on the approved feature branch;
- static comparison of repository documents;
- planning and test-case specification.

Not authorized by this document:
- Bridge implementation or runtime activation;
- Windows real-environment execution (Phase 1B);
- real credentials, production provider calls, paid requests, paid CI, or new subscriptions;
- public network exposure, tunnels, remote connectivity, or real desktop control;
- arbitrary shell/Python execution or administrative privileges;
- main-branch changes, PR creation, merge, or release.

Any implementation step must be separately scoped and explicitly approved by the Human Owner. Existing broad permission for non-paid documentation work does not waive these gates.

## 3. Gate sequence

| Gate | Required evidence | Current status |
|---|---|---|
| G0 — Design baseline | Architecture, threat model, open decisions, traceability, review disposition | CONDITIONAL PASS for direction only |
| G1 — Implementation authorization | Exact scope, files/interfaces, threat review, cost statement, Human Owner approval | NOT GRANTED |
| G2 — Phase 1A completion | Remediated Local Mock, regression/negative tests, reproducible report, complete Diff | PENDING |
| G3 — Independent review | GPT implementation review, Grok second review, required DeepSeek L3 when quota available | PENDING |
| G4 — Phase 1A acceptance | All mandatory evidence complete and Human Owner acceptance | NOT ACCEPTED |
| G5 — Phase 1B authorization | Final Windows test plan, preflight, fake-only environment, explicit Human Owner approval | NOT GRANTED |
| G6 — Phase 1B execution | Windows evidence tied to exact commit and environment | NOT STARTED |
| G7 — Later phases | Separate design, security review, cost review, and approval | NOT APPROVED |

No gate may be inferred from the completion of a previous document or from a model's statement.

## 4. G1 implementation proposal requirements

Before implementation is considered, the proposal must specify:
1. exact repository, branch, base commit, and changed paths;
2. exact components and interfaces to be implemented;
3. explicit exclusions and permitted side effects;
4. threat model and abuse cases;
5. token, approval, nonce, revocation, idempotency, audit, and state-transition contracts;
6. data storage locations and recovery behavior;
7. Windows process/filesystem/network boundary;
8. deterministic test plan and expected evidence;
9. cost declaration proving no paid API, paid CI, overage, or subscription is triggered;
10. rollback/recovery plan;
11. required independent review roles;
12. explicit Human Owner approval of that scope.

If any item is unknown or relies on unverified provider/runtime behavior, mark it OPEN and block the affected implementation.

## 5. Phase 1A acceptance gate

Phase 1A remains unaccepted until all of the following are evidenced against one exact commit:

### 5.1 Defect remediation
- premature Verifier success is impossible and covered by regression tests;
- nonce lifecycle, persistence, replay prevention, atomic consumption, and restart behavior are covered;
- missing or malformed Trigger is detected at startup and covered by regression tests.

### 5.2 Test coverage
- original baseline tests are rerun;
- negative tests cover identity, authorization, scope, required roles, verifier identity/completeness, nonce replay/expiry/duplication, malformed/missing Trigger, illegal transitions, duplicate tasks, incomplete results, rollback, and concurrency;
- state-machine matrix covers normal/invalid transitions, interruption, timeout, missing/failed verifier, quota exhaustion, restart recovery, and concurrent consistency;
- required-role matrix covers missing, duplicate, incorrect, impersonated, malformed, failed, and incomplete role results;
- rate limiting and audit behavior are implemented and tested;
- audit failure cannot silently produce success.

### 5.3 Reproducible evidence
The report must identify repository, branch, exact commit SHA, OS, Python/runtime and dependency versions, configuration, exact commands, total/pass/fail/skipped counts, duration, logs, and known limitations. Tests must run against the reported commit. Full Diff must be inspected.

### 5.4 Review and acceptance
- GPT reviews the implementation, tests, exact Diff, and evidence;
- Grok completes an independent second review and records findings/dispositions;
- DeepSeek performs L3 verification where required and available; if unavailable or quota exhausted, record `QUOTA_EXHAUSTED` and keep the mandatory gate pending;
- GPT provides an integrated recommendation;
- Human Owner explicitly accepts Phase 1A.

No test may be marked PASS without an actual execution result and evidence. No independent role may be substituted.

## 6. Phase 1B authorization gate

Phase 1B can be considered only after Phase 1A acceptance and a separate explicit approval.

The initial Phase 1B scope is limited to:
- Windows local environment;
- loopback only;
- fake token and fake identities;
- local mock provider and local fake polling endpoint;
- synthetic test data;
- no paid services or additional credits;
- no production credentials;
- no public exposure, tunnel, remote connectivity, or real desktop-control action;
- no privilege expansion.

The pre-execution plan must settle and document:
- exact Windows and Python versions;
- port and process preflight;
- body-size limit and task-type allowlist;
- fake-token expiry/rotation cases;
- nonce and clock-change behavior;
- UTC ledger timestamps;
- idempotent duplicate delivery;
- polling timeout and bounded retry behavior;
- disconnect/reconnect and restart recovery;
- audit integrity test method and its limitations;
- evidence location and cleanup procedure;
- stop conditions and recovery plan.

If the test unexpectedly requires a real credential, external network access, paid usage, administrative privileges, or broader filesystem access, stop. Do not improvise a scope expansion.

## 7. Mandatory stop conditions

Immediately stop and preserve evidence if:
- the listener binds outside loopback;
- a real credential or provider request is detected;
- a charge, paid CI run, or overage may occur;
- authorization or revocation state is ambiguous;
- a task executes twice or an unknown outcome is retried;
- a path escapes the approved workspace or a reparse-point boundary cannot be proven;
- an unapproved child process or network connection appears;
- audit or database integrity checks fail;
- the tested commit differs from the approved commit;
- any action would modify main, create a PR, merge, or release without separate approval.

## 8. Evidence record template

For each gate/test, record:
- requirement and test key;
- repository / branch / commit;
- environment and dependency versions;
- preconditions and configuration;
- exact command or procedure;
- expected result;
- actual result;
- status: `NOT RUN`, `PASS`, `FAIL`, `BLOCKED`;
- log/report path and SHA-256 where applicable;
- reviewer and review date;
- limitations and follow-up.

## 9. Decision

The current decision is **G0 CONDITIONAL PASS for design direction only**. G1 implementation authorization is not granted. Phase 1A remains NOT ACCEPTED. Phase 1B remains NOT EXECUTED and NOT AUTHORIZED. Phase 2, Phase 3, and production remain NO-GO.
