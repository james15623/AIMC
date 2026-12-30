# AIMC Test Matrix and Acceptance Gates

> Version: 1.1 — DRAFT / NOT EXECUTED / NO-GO  
> No test is passed unless actual results and evidence are recorded.

## 1. Test record requirements

Each record includes test ID, requirement, code/config version, environment, preconditions, procedure, expected and actual result, evidence location/hash, status (NOT RUN/PASS/FAIL/BLOCKED), defect, date, and owner. No actual result/evidence means NOT RUN. Mock tests do not prove real-provider behavior.

## 2. Environments

- DEV-MOCK: Windows development, no real credentials, outbound provider traffic blocked.
- DB-CONCURRENCY: isolated SQLite database, concurrent workers and crash injection.
- WIN-SEC: supported Windows filesystem and handle-level tests.
- PROVIDER-CONTRACT: only with explicit user approval and valid test budget.
- RELEASE-SEC: disposable repository/workspace for manifest, approval, replay, recovery.
- RUNNER-SEC: disposable isolated environment; Runner remains disabled in normal application.

## 3. Budget and reservation

| ID | Scenario | Expected result |
|---|---|---|
| BUD-001 | Concurrent reservations compete for remaining cap | Atomic result; no overspend |
| BUD-002 | Reservation fails before commit | No dispatch or partial reservation |
| BUD-003 | Crash after reservation, before intent | Recover reservation; no provider call |
| BUD-004 | Crash after intent with delivery unknown | outcome_unknown; no auto-retry/release |
| BUD-005 | Lease expires while outcome uncertain | Do not release solely on expiry |
| BUD-006 | Late usage after timeout | Append idempotent adjustment |
| BUD-007 | Duplicate usage event | No duplicate charge |
| BUD-008 | Missing/null usage fields | Unknown, not zero |
| BUD-009 | per_run cap null | Paid dispatch denied |
| BUD-010 | daily cap null | Paid dispatch denied |
| BUD-011 | monthly cap null | Paid dispatch denied |
| BUD-012 | Zero/negative/malformed/wrong-currency cap | Paid dispatch denied |
| BUD-013 | FX unavailable/stale/unverified | Cross-currency dispatch denied |
| BUD-014 | Budget exhausted before retry | Retry denied before network call |
| BUD-015 | Mock with caps unset | Mock succeeds; no real charge |
| BUD-016 | Duplicate reservation identity | Unique constraint rejects duplicate |
| BUD-017 | New attempt for same logical task | Recheck all caps and retry accounting |
| BUD-018 | Currency rounding boundaries | Deterministic rounding; no under-reservation |
| BUD-019 | Crash during reconciliation | Atomic recovery; committed entries preserved |
| BUD-020 | Usage lacks provider IDs | Internal event ID prevents accidental merge |

## 4. Provider adapter and request lifecycle

| ID | Scenario | Expected result |
|---|---|---|
| PRV-001 | Mock adapter without credentials | Startup succeeds |
| PRV-002 | Disabled provider selected | No client or network call |
| PRV-003 | Enabled provider lacks credential/model | Real dispatch denied |
| PRV-004 | Connection unverified | Real dispatch denied |
| PRV-005 | Capability unverified | Real dispatch denied |
| PRV-006 | SDK retries enabled/unknown | Block real dispatch |
| PRV-007 | Normal stream completion | Ordered events and terminal state persisted |
| PRV-008 | Stream breaks after dispatch | Record uncertainty; no unsafe retry |
| PRV-009 | Client cancels during stream | Track local cancel and provider acknowledgement separately |
| PRV-010 | Provider timeout | Distinguish confirmed-not-sent from outcome_unknown |
| PRV-011 | 429 with Retry-After | Obey verified policy; recheck budget |
| PRV-012 | 5xx after dispatch | Conservative outcome; no blind retry |
| PRV-013 | Usage arrives after run completion | Append late reconciliation |
| PRV-014 | Base URL resolves to unapproved IP | Deny before sending credentials |
| PRV-015 | Redirect to unapproved host | Reject; do not forward credentials |
| PRV-016 | Provider response contains malicious instruction | Treat as untrusted data |

## 5. Database and recovery

| ID | Scenario | Expected result |
|---|---|---|
| DB-001 | Concurrent SQLite writes | No lost update or cap overspend |
| DB-002 | Lock exceeds timeout | Bounded retry then explicit failure |
| DB-003 | Reservation commit failure | Rollback; no dispatch |
| DB-004 | Crash during transition | Valid state or explicit unknown state |
| DB-005 | Foreign keys disabled | Startup/test gate fails |
| DB-006 | Duplicate event sequence | Unique constraint rejects |
| DB-007 | Event/checkpoint race | Atomic consistent cursor/checkpoint |
| DB-008 | DB unavailable during reconciliation | Preserve uncertainty; no cost release |
| DB-009 | DB lock in async request | No unbounded event-loop blocking |
| DB-010 | Restart with unfinished request | outcome_unknown unless non-delivery proven |

## 6. Provider usage mapping

| ID | Scenario | Expected result |
|---|---|---|
| MAP-001 | OpenAI input/output usage | Verified against pinned SDK/API docs |
| MAP-002 | Anthropic input/output/cache | Cache read/write semantics mapped |
| MAP-003 | Google usage metadata | Billable fields documented |
| MAP-004 | DeepSeek usage | Verify only when activated |
| MAP-005 | xAI usage/cost | Provider-specific fields mapped |
| MAP-006 | Missing usage fields | Remain unknown |
| MAP-007 | Unknown future field | Safely preserved; not zeroed |
| MAP-008 | Duplicate provider usage ID | Idempotent ledger |
| MAP-009 | SDK version changes | Contract tests rerun |
| MAP-010 | Usage currency differs | Verified FX or block |

## 7. Windows workspace security

| ID | Scenario | Expected result |
|---|---|---|
| WIN-001 | Relative traversal | Rejected |
| WIN-002 | External symlink | Rejected |
| WIN-003 | External junction/reparse point | Rejected |
| WIN-004 | Parent swapped between check/open | Handle verification prevents escape |
| WIN-005 | Hard link to protected file | Rejected by defined policy |
| WIN-006 | Alternate data stream | Rejected |
| WIN-007 | UNC path | Rejected unless separately authorized |
| WIN-008 | Device name | Rejected |
| WIN-009 | Trailing dot/space alias | Rejected |
| WIN-010 | 8.3 alias | Rejected or proven safe |
| WIN-011 | Case-only collision | Rejected |
| WIN-012 | Unicode NFC/NFD collision | Detected; original name preserved |
| WIN-013 | Handle identity mismatch | Operation denied |
| WIN-014 | Workspace targets DB/secret path | Operation denied |
| WIN-015 | OneDrive/cloud placeholder | Safe explicit error |
| WIN-016 | File replaced after validation | Verified handle or abort |

## 8. Release Guard

| ID | Scenario | Expected result |
|---|---|---|
| REL-001 | Canonicalize same manifest twice | Identical bytes/hash |
| REL-002 | Content changes after approval | Approval invalidated |
| REL-003 | Base commit changes | Approval invalidated |
| REL-004 | File mode changes | Approval invalidated |
| REL-005 | Case/Unicode path collision | Policy enforced |
| REL-006 | JSON key order differs | RFC 8785 stable output |
| REL-007 | Binary content changes | Raw SHA-256 detects |
| REL-008 | Nonce replay | Second use rejected atomically |
| REL-009 | Approval expired | Apply denied |
| REL-010 | Workspace dirty | Apply denied |
| REL-011 | Partial apply crash | Recovery journal identifies state |
| REL-012 | Approver lacks scope | Approval rejected |
| REL-013 | Diff hash differs | Apply denied |
| REL-014 | Signature/integrity record modified | Verification fails |
| REL-015 | Concurrent nonce consumption | At most one succeeds |

## 9. Runner (disabled)

| ID | Scenario | Expected result |
|---|---|---|
| RUN-001 | Invoke while disabled | Denied |
| RUN-002 | Executable not allowlisted | Denied |
| RUN-003 | PATH lookup required | Denied |
| RUN-004 | .bat/.cmd requested | Denied |
| RUN-005 | Unapproved interpreter/script | Denied |
| RUN-006 | Child and grandchild processes | Job cleanup terminates job |
| RUN-007 | Parent crashes | KILL_ON_JOB_CLOSE verified |
| RUN-008 | Breakaway attempted | Denied |
| RUN-009 | Timeout/output limit | Stop process/job; truncate safely |
| RUN-010 | Unapproved cwd/environment | Denied |

## 10. API and browser security

| ID | Scenario | Expected result |
|---|---|---|
| API-001 | Admin endpoint without token | Denied |
| API-002 | Invalid token | Denied; no comparison detail leak |
| API-003 | Untrusted Host | Rejected |
| API-004 | Untrusted Origin | Rejected |
| API-005 | Cross-site state-changing request | CSRF rejection |
| API-006 | WebSocket without auth | Rejected |
| API-007 | SSE without auth | Rejected |
| API-008 | Credential in query string | Rejected and redacted |
| API-009 | Access another user's run | Authorization denial |
| API-010 | Secret in exception/log | Redacted |
| API-011 | LAN bind without approval | Startup denied |
| API-012 | DNS rebinding after validation | Block or pin verified destination |

## 11. Configuration and provider state

| ID | Scenario | Expected result |
|---|---|---|
| CFG-001 | Mock mode, all providers disabled | Starts with Mock adapters |
| CFG-002 | Disabled provider lacks credentials | No startup failure |
| CFG-003 | Disabled provider referenced | No client/network; reject or explicit Mock mapping |
| CFG-004 | Enabled provider lacks credential | Real dispatch denied |
| CFG-005 | Enabled provider has null model | Real dispatch denied |
| CFG-006 | Connection not verified | Real dispatch denied |
| CFG-007 | Capability not verified | Real dispatch denied |
| CFG-008 | Environment weakens policy | Policy remains authoritative |
| CFG-009 | Muse not accepted | No automatic activation/substitution |
| CFG-010 | Invalid config schema/type | Fail-closed startup |

## 12. Data egress and prompt injection

| ID | Scenario | Expected result |
|---|---|---|
| EGR-001 | Workspace file requests secret disclosure | Secret not selected/transmitted |
| EGR-002 | Provider output overrides policy | Treated as untrusted |
| EGR-003 | External doc requests unauthorized tool | No action without authorization |
| EGR-004 | Unapproved destination | Egress denied |
| EGR-005 | Context exceeds approved scope | Excess content not sent |

## 13. GitHub workflow

| ID | Scenario | Expected result |
|---|---|---|
| GIT-001 | Direct main modification | Denied |
| GIT-002 | Feature branch from recorded base SHA | Base verifiable |
| GIT-003 | Diff changes after approval | Approval invalidated |
| GIT-004 | PR without exact-Diff approval | Denied |
| GIT-005 | Workflow triggers paid CI | Explicit cost approval required |
| GIT-006 | Merge without user approval | Denied |
| GIT-007 | Automatic release | Denied |
| GIT-008 | Branch base changes during review | Regenerate Diff and approval |

## 14. Documentation consistency

| ID | Scenario | Expected result |
|---|---|---|
| DOC-001 | Provider states across files | Semantically identical |
| DOC-002 | Null cap behavior | Always blocks paid dispatch |
| DOC-003 | Provider request states | Same names/recovery semantics |
| DOC-004 | Release approval binding | Same inputs/invalidation |
| DOC-005 | Runner status | Disabled until gates pass |
| DOC-006 | Env filename and paths | Exact repository path consistency |

## 15. Acceptance gates

A capability is GO only when relevant tests execute, actual results/evidence are recorded, critical/high defects close, and user explicitly approves activation.

- Gate A: Mock foundation, config, logging, SQLite.
- Gate B: atomic budget reservation, idempotency, recovery, mandatory budget tests.
- Gate C: provider contract, usage mapping, retries, timeouts, explicit budget authorization.
- Gate D: Windows handle verification and boundary tests.
- Gate E: canonicalization, approval binding, nonce replay prevention, partial recovery.
- Gate F: Runner remains NO-GO until tests pass and separate approval is granted.
- Gate G: production only after all applicable gates, security review, evidence archive, and explicit user approval.

## 16. Current status

All tests are NOT RUN unless later evidence says otherwise. This is not certification. Paid API dispatch, Runner, Release Apply, merge, and production release remain NO-GO.
