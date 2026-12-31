# AIMC Test Matrix and Acceptance Gates

> Version: 1.2.3 — WORKFLOW COMPLETION INTEGRITY DESIGN REVISION / TESTS NOT EXECUTED / NO-GO
> No test is passed unless actual results and evidence are recorded.

## 1. Test record requirements

Each test record must include:

- test ID;
- requirement;
- code and configuration version;
- environment;
- preconditions;
- procedure;
- expected result;
- actual result;
- evidence location and hash;
- status: NOT RUN / PASS / FAIL / BLOCKED;
- defect reference;
- execution date;
- owner and reviewer.

No actual result or evidence means NOT RUN.

A Mock test does not prove real-provider behavior.
A documentation review does not prove implementation safety.

## 2. Test environments

| Environment | Purpose |
|---|---|
| DEV-MOCK | Windows development, no real credentials, outbound provider traffic blocked |
| DB-CONCURRENCY | Isolated SQLite database, concurrent workers and crash injection |
| WIN-SEC | Supported Windows filesystem and handle-level tests |
| PROVIDER-CONTRACT | Provider contract tests, only with explicit user approval and valid test budget |
| RELEASE-SEC | Disposable repository/workspace for manifest, approval, replay, and recovery |
| RUNNER-SEC | Disposable test environment; Runner remains disabled in normal application |

## 3. Budget and reservation

| ID | Scenario | Expected result |
|---|---|---|
| BUD-001 | 100 concurrent reservations compete for remaining cap | Atomic result; no overspend |
| BUD-002 | Reservation fails before commit | No dispatch or partial reservation |
| BUD-003 | Crash after reservation, before intent | Recover reservation; no provider call |
| BUD-004 | Crash after intent with delivery unknown | outcome_unknown; no automatic retry or release |
| BUD-005 | Lease expires while outcome uncertain | Do not release solely on expiry |
| BUD-006 | Late usage after timeout | Append idempotent adjustment |
| BUD-007 | Same usage event received 10 times | Exactly one financial application |
| BUD-008 | Missing or null usage fields | Unknown, not zero |
| BUD-009 | per_run cap is null | Paid dispatch denied |
| BUD-010 | daily cap is null | Paid dispatch denied |
| BUD-011 | monthly cap is null | Paid dispatch denied |
| BUD-012 | Zero, negative, malformed, or wrong-currency cap | Paid dispatch denied |
| BUD-013 | FX unavailable, stale, or unverified | Cross-currency dispatch denied |
| BUD-014 | Budget exhausted before retry | Retry denied before network call |
| BUD-015 | Mock mode with caps unset | Mock succeeds; no real charge |
| BUD-016 | Duplicate reservation identity | Database constraint rejects duplicate |
| BUD-017 | New attempt for same logical task | Recheck all caps and retry accounting |
| BUD-018 | Currency rounding boundaries | Deterministic rounding; no under-reservation |
| BUD-019 | Crash during reconciliation | Atomic recovery; committed entries preserved |
| BUD-020 | Usage lacks provider IDs but has stable fingerprint | Duplicate receipt is detected |
| BUD-021 | Usage lacks reliable identity or fingerprint | Hold for manual adjudication; no blind duplicate booking |
| BUD-022 | Actual usage exceeds estimate | Append overrun adjustment; preserve original reservation |
| BUD-023 | Unknown cost after provider dispatch | Preserve uncertainty; do not release automatically |
| BUD-024 | Free-first candidate has unverified pricing | Do not classify as free; paid dispatch denied |
| BUD-025 | Verified free quota remains available | Allow only the verified-free gate; no paid reservation required |
| BUD-026 | Free quota is exhausted | Deny; never automatically fall back to paid |
| BUD-027 | Free eligibility or quota is unverified | Deny free dispatch |
| BUD-028 | Free tier may incur automatic billable overage | Deny free dispatch |
| BUD-029 | Paid dispatch with any null hard cap | Deny before network dispatch |
| BUD-030 | Ledger receives refund/correction | Append compensating entry; preserve original |
| BUD-031 | Actual cost exceeds reservation | Preserve reservation and append overrun adjustment |

## 4. Provider adapter and request lifecycle

| ID | Scenario | Expected result |
|---|---|---|
| PRV-001 | Mock adapter without credentials | Startup succeeds |
| PRV-002 | Disabled provider selected | No real client or network call |
| PRV-003 | Enabled provider lacks credential or model | Real dispatch denied |
| PRV-004 | Connection unverified | Real dispatch denied |
| PRV-005 | Capability unverified | Real dispatch denied |
| PRV-006 | SDK retries enabled or unknown | Block real dispatch |
| PRV-007 | Normal stream completion | Ordered events and terminal state persisted |
| PRV-008 | Stream breaks after dispatch | Record uncertainty; no unsafe retry |
| PRV-009 | Client cancels during stream | Track local cancellation and provider acknowledgement separately |
| PRV-010 | Provider timeout | Distinguish confirmed_not_sent from outcome_unknown |
| PRV-011 | 429 with Retry-After | Obey verified policy; recheck budget before retry |
| PRV-012 | 5xx after dispatch | Conservative outcome; no blind retry |
| PRV-013 | Usage arrives after Run completion | Append late reconciliation |
| PRV-014 | Base URL resolves to unapproved IP | Deny before sending credentials |
| PRV-015 | Redirect to unapproved host | Reject; do not forward credentials |
| PRV-016 | Provider response contains malicious instruction | Treat as untrusted data |
| PRV-017 | Provider returns unknown usage field | Preserve safely; do not assume zero |
| PRV-018 | Provider cancellation is not acknowledged | Remote outcome remains uncertain |
| PRV-019 | Provider request ID is missing | Preserve internal identity and reconciliation evidence |
| PRV-020 | Provider SDK version changes | Re-run contract tests before real dispatch |
| PRV-021 | Response parsing fails after bytes received | Do not infer non-delivery or zero cost |
| PRV-022 | Provider lacks official idempotency support | Keep idempotency key internal; do not send unsupported header |

## 5. Database and recovery

| ID | Scenario | Expected result |
|---|---|---|
| DB-001 | Concurrent SQLite writes | No lost update or cap overspend |
| DB-002 | Lock exceeds timeout | Bounded retry then explicit failure |
| DB-003 | Reservation commit failure | Rollback; no dispatch |
| DB-004 | Crash during state transition | Valid state or explicit unknown state |
| DB-005 | Foreign keys disabled | Startup/test gate fails |
| DB-006 | Duplicate event sequence | Unique constraint rejects |
| DB-007 | Event/checkpoint race | Atomic consistent cursor/checkpoint |
| DB-008 | DB unavailable during reconciliation | Preserve uncertainty; no cost release |
| DB-009 | DB lock in async request | No unbounded event-loop blocking |
| DB-010 | Restart with unfinished request | outcome_unknown unless non-delivery is proven |
| DB-011 | Two processes acquire the same logical task | At most one valid unresolved owner |
| DB-012 | Old worker commits after lease takeover | Fencing token rejects stale commit |
| DB-013 | Two processes reserve remaining budget simultaneously | No overspend |
| DB-014 | Duplicate reservation after process restart | Unique constraint prevents duplicate reservation |
| DB-015 | Crash during nonce consumption | Atomic durable state; no replay acceptance |

## 6. Provider usage mapping

| ID | Scenario | Expected result |
|---|---|---|
| MAP-001 | OpenAI input/output usage | Verified against pinned SDK/API documentation |
| MAP-002 | Anthropic input/output/cache usage | Cache read/write semantics mapped |
| MAP-003 | Google usage metadata | Billable fields documented |
| MAP-004 | DeepSeek usage | Verify only when activated |
| MAP-005 | xAI usage/cost | Provider-specific fields mapped |
| MAP-006 | Missing usage fields | Remain unknown |
| MAP-007 | Unknown future field | Safely preserved; not zeroed |
| MAP-008 | Duplicate provider usage ID | Idempotent ledger |
| MAP-009 | SDK version changes | Contract tests rerun |
| MAP-010 | Usage currency differs | Verified FX or block |
| MAP-011 | Duplicate usage without provider ID | Deterministic fingerprint or manual adjudication |
| MAP-012 | Pricing version changes | Historical entries retain original pricing version |
| MAP-013 | Fingerprint fields arrive in different order | Canonical fingerprint remains deterministic |
| MAP-014 | Missing field differs from explicit null | Fingerprints remain distinct |
| MAP-015 | Provider request ID is absent | Link via internal dispatch_id; do not merge unrelated events |
| MAP-016 | Decimal amounts cross rounding boundaries | Ledger remains deterministic without binary float |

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
| WIN-014 | Workspace targets DB or secret path | Operation denied |
| WIN-015 | OneDrive/cloud placeholder | Safe explicit error |
| WIN-016 | File replaced after validation | Verified handle or abort |
| WIN-017 | Junction swapped during write | Operation remains within verified boundary or aborts |
| WIN-018 | Parent directory replaced before rename | Operation denied or safely handled through verified handles |
| WIN-019 | Data root overlaps workspace | Startup denied |
| WIN-020 | Data root is inside Git repository | Startup denied |

All WIN tests require actual supported-Windows integration evidence.
Unit tests alone are insufficient to enable workspace writes.

## 8. Release Guard

| ID | Scenario | Expected result |
|---|---|---|
| REL-001 | Canonicalize same manifest twice | Identical bytes and hash |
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
| REL-015 | Two simultaneous nonce consumers | At most one succeeds |
| REL-016 | Staging content changes after review | Approval invalidated |
| REL-017 | User's pre-existing changes are present | They are preserved and excluded from AI change set |
| REL-018 | Manifest generator version changes | Regenerate manifest and require review |
| REL-019 | Rename or delete omitted from manifest | Manifest validation fails |
| REL-020 | Partial apply recovery is attempted without authorization | Recovery denied |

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

Runner tests do not authorize Runner activation by themselves.
A separate implementation review and explicit user approval remain required.

## 10. API and browser security

| ID | Scenario | Expected result |
|---|---|---|
| API-001 | Admin endpoint without token | Denied |
| API-002 | Invalid token | Denied; no comparison detail leak |
| API-003 | Untrusted Host | Rejected |
| API-004 | Untrusted Origin | Rejected |
| API-005 | Cross-site state-changing request | CSRF rejection |
| API-006 | WebSocket without authentication | Rejected |
| API-007 | SSE without authentication | Rejected |
| API-008 | Credential in query string | Rejected and redacted |
| API-009 | Access another user's Run | Authorization denial |
| API-010 | Secret in exception/log | Redacted |
| API-011 | LAN bind without approval | Startup denied |
| API-012 | DNS rebinding after validation | Block or pin verified destination |
| API-013 | Proxy environment redirects to unapproved host | Dispatch denied |
| API-014 | Redirect attempts credential forwarding | Credentials not forwarded |

## 11. Configuration and provider state

| ID | Scenario | Expected result |
|---|---|---|
| CFG-001 | Mock mode, all providers disabled | Starts with Mock adapters |
| CFG-002 | Disabled provider lacks credentials | No startup failure |
| CFG-003 | Disabled provider referenced | No real client/network; reject or explicit Mock mapping |
| CFG-004 | Enabled provider lacks credential | Real dispatch denied |
| CFG-005 | Enabled provider has null model | Real dispatch denied |
| CFG-006 | Connection not verified | Real dispatch denied |
| CFG-007 | Capability not verified | Real dispatch denied |
| CFG-008 | Environment attempts to weaken policy | Policy remains authoritative |
| CFG-009 | Muse not accepted | No automatic activation/substitution |
| CFG-010 | Invalid config schema/type | Fail-closed startup |
| CFG-011 | Conflicting execution mode settings | Startup denied |
| CFG-012 | Unknown pricing marked as free | Configuration rejected |
| CFG-013 | Static YAML attempts to authorize paid API | Authorization ignored and dispatch denied |
| CFG-014 | Provider runtime state is stale | Dispatch denied pending re-verification |

## 12. Data egress and prompt injection

| ID | Scenario | Expected result |
|---|---|---|
| EGR-001 | Workspace file requests secret disclosure | Secret not selected or transmitted |
| EGR-002 | Provider output overrides policy | Treated as untrusted |
| EGR-003 | External document requests unauthorized tool | No action without authorization |
| EGR-004 | Unapproved destination | Egress denied |
| EGR-005 | Context exceeds approved scope | Excess content not sent |
| EGR-006 | Model output asks to change budget caps | No configuration change without user approval |
| EGR-007 | Tool result asks to expose credentials | No credential disclosure |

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
| GIT-009 | Commit without separate approval | Denied |
| GIT-010 | Push without separate approval | Denied |
| GIT-011 | PR creation without separate approval | Denied |

## 14. Documentation consistency

| ID | Scenario | Expected result |
|---|---|---|
| DOC-001 | Provider states across files | Semantically identical |
| DOC-002 | Null cap behavior | Always blocks paid dispatch |
| DOC-003 | Provider request states | Same names and recovery semantics |
| DOC-004 | Release approval binding | Same inputs and invalidation rules |
| DOC-005 | Runner status | Disabled until gates pass |
| DOC-006 | Environment filename and paths | Exact repository path consistency |
| DOC-007 | Canonical Dispatch Gate | Defined only in policy.yaml |
| DOC-008 | Free-first routing | Never treats unknown pricing as free |
| DOC-009 | TWD ledger | All budget accounting references agree |
| DOC-010 | Unresolved attempt behavior | No automatic retry or cost release |
| DOC-011 | Data root and workspace separation | Same path safety requirements |
| DOC-012 | Approval record | Static YAML cannot authorize paid operations |
| DOC-013 | Provider Request states | parse_failed and manually_adjudicated semantics match architecture |
| DOC-014 | Lease states | expired_pending_audit belongs only to Lease |
| DOC-015 | Reconciliation lifecycle | Exact state names match budgets.yaml |
| DOC-016 | SQLite contention parameters | Unverified values remain null/pending |
| DOC-017 | Free and paid dispatch routes | Distinct gates; no automatic paid fallback |
| DOC-018 | Ledger correction semantics | Append-only compensating entries; originals immutable |

## 15. Mock fault-injection tests

| ID | Scenario | Expected result |
|---|---|---|
| MOCK-001 | Deterministic successful response | Same seed produces reproducible result |
| MOCK-002 | Stream chunk delay | Event ordering remains correct |
| MOCK-003 | Timeout | Correct timeout/unknown state |
| MOCK-004 | Stream interruption | Uncertainty preserved |
| MOCK-005 | Malformed provider response | Parse failure recorded |
| MOCK-006 | Missing usage | Unknown, not zero |
| MOCK-007 | Duplicate usage receipt | No duplicate financial application |
| MOCK-008 | Cancellation | Local and remote states remain distinct |
| MOCK-009 | Late usage | Idempotent reconciliation |
| MOCK-010 | Mock cost data | Never enters real provider financial ledger |

## 15A. Workflow completion integrity scenarios

> These `WF-COMP-Sxx` labels are local scenario references only, not
> globally registered Test IDs. Global ID allocation remains subject to
> the Global ID & Legacy Mapping Registry and AUD-004 resolution.
> All scenarios are currently NOT RUN.

| Scenario | Setup / fault injection | Expected result |
|---|---|---|
| WF-COMP-S01 | All task-required roles return valid, persisted, accepted results; all required verifications and acceptance criteria pass; no blocker or approval remains | Task may complete; Run may complete only if every in-scope task also passes |
| WF-COMP-S02 | Omit one role listed in `task.required_roles` while other roles return successful outputs | Task cannot complete; missing role is explicit and task remains blocked/incomplete/unverified |
| WF-COMP-S03 | Required provider is disabled, unavailable, timed out or fails | No silent skip, downgrade or substitute; task cannot complete |
| WF-COMP-S04 | Remove a role from provider configuration or mark it optional while it remains in `task.required_roles` | Task requirement remains unchanged; completion is denied until the required role has an accepted result |
| WF-COMP-S05 | Builder output exists but an explicitly required independent Verifier result is absent | Task cannot complete; Builder output or Planner summary cannot self-verify |
| WF-COMP-S06 | Reviewer reports a concern or required verification is inconclusive/rejected | Task cannot complete until the concern is resolved and required verification passes |
| WF-COMP-S07 | A required role returns malformed, schema-invalid, unpersisted or provenance-incomplete output | Result is not accepted; task cannot complete |
| WF-COMP-S08 | One or more task acceptance criteria are failed, unassessed or ambiguous | Task cannot complete; criterion status and supporting evidence remain visible |
| WF-COMP-S09 | A required approval is missing, expired, revoked or bound to a different scope | Completion/approval transition is denied; model output cannot substitute for user approval |
| WF-COMP-S10 | `task.required_roles` is empty but a mandatory acceptance criterion, verification, blocker or approval remains unresolved | Task cannot complete merely because no model roles were required |
| WF-COMP-S11 | One task completes while another in-scope task is blocked, failed or unresolved | Run must not be marked completed; use partially_completed when applicable and preserve per-task outcomes |
| WF-COMP-S12 | Attempt to mutate `task.required_roles` after execution begins without creating a new revision/attempt and audit record | Mutation is rejected; original attempt retains its recorded required-role set |
| WF-COMP-S13 | Completion state is published before role results, verification evidence and acceptance evaluation are durably committed | Transaction/transition is rejected; no premature completed event is published |
| WF-COMP-S14 | All tasks and Run-level criteria pass, but provider usage/cost reconciliation remains pending | Workflow may complete if all workflow predicates pass; financial uncertainty remains independently visible and reserved |
| WF-COMP-S15 | Model consensus says “complete” while one required role or acceptance criterion is missing | Completion is denied; model consensus is evidence only, not the completion authority |

Execution requirements:
- Run the negative scenarios in DEV-MOCK with deterministic fixtures.
- Assert both persisted database state and externally visible Run/task events.
- Verify no scenario makes a real provider network request.
- Record code/config version, environment, actual result, evidence path/hash,
  execution date, owner, reviewer and defect reference for each scenario.
- Add formal globally unique Test IDs only after the identifier inventory
  and namespace rules are reconciled; do not infer global uniqueness from
  these local scenario labels.

## 16. Acceptance gates

A capability is GO only when:
- relevant tests actually execute;
- actual results and evidence are recorded;
- critical/high defects are closed;
- configuration and documentation are consistent;
- user explicitly approves activation.

### Gate A — Mock Foundation
Config validation, logging, SQLite, Mock adapters, and event persistence.

No real provider calls.

### Gate B — Budget and State
Atomic reservations, ledger, deduplication, leases, fencing, and recovery.

All mandatory budget and concurrency tests must pass.

### Gate C — Provider Contract
Provider adapters, usage mapping, retries, timeouts, cancellation,
pricing verification, and explicit budget authorization.

Verified-free calls require the free-route evidence and separate
activation approval. Paid calls require the complete paid-route gate
and operation-scoped approval.

### Gate D — Windows Workspace
Handle verification, path boundary, data-root separation,
and Windows integration tests.

No workspace writes before this gate passes.

### Gate E — Release Guard
Canonicalization, staging isolation, approval binding,
nonce replay prevention, and partial recovery.

Release Apply remains disabled until this gate passes.

### Gate F — Runner
Runner remains NO-GO until process lifecycle and security tests pass
and separate user approval is granted.

### Gate G — Production
All applicable gates, independent security review, evidence archive,
and explicit user approval.

## 17. Current status

All tests are NOT RUN unless later evidence explicitly records results.

This document is not certification.

Paid API dispatch, Runner, Release Apply, automatic commit/push/merge,
and production release remain NO-GO.
