# AIMC Test Matrix

**Version:** 1.0  
**Status:** Design Baseline Candidate  
**Execution Status:** NOT EXECUTED

## 1. Testing Principles

Every test must record:

- Test ID.
- Test environment.
- Preconditions.
- Test procedure.
- Expected result.
- Actual result.
- Evidence reference.
- Pass / Fail status.
- Related defect ID.

A test must not be marked PASS without recorded execution evidence.

Design requirements are not equivalent to executed tests.

## 2. Test Environments

### ENV-01: Development Environment

- Windows.
- Python 3.12+.
- SQLite.
- Mock Provider adapters.

### ENV-02: Windows Security Environment

- Windows filesystem.
- Real symbolic links.
- Junctions.
- Reparse points.
- File handle verification.

### ENV-03: Provider Integration Environment

- Official Provider APIs.
- Verified SDK versions.
- Valid test credentials.
- Controlled API usage.

### ENV-04: Canonicalization Environment

- UTF-8.
- Unicode normalization.
- Windows path semantics.
- Binary file hashing.

## 3. Budget and Reservation Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| BUD-001 | Concurrent budget reservations | No over-reservation |
| BUD-002 | Lease expiration | Uncertain charges remain reserved |
| BUD-003 | Application restart during active request | Safe recovery without premature release |
| BUD-004 | Late Provider usage | Idempotent reconciliation |
| BUD-005 | Partial Provider failure | Confirmed and uncertain costs remain distinguishable |

## 4. Provider Request Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| PRV-001 | Request confirmed not sent | Safe retry permitted |
| PRV-002 | Timeout after possible dispatch | Outcome marked unknown |
| PRV-003 | Stream interruption | Uncertain cost preserved |
| PRV-004 | HTTP success but parsing failure | Usage uncertainty preserved |
| PRV-005 | Client-side cancellation | Remote outcome not assumed |
| PRV-006 | Retry after ambiguous delivery | No automatic duplicate request |

## 5. Database Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| DB-001 | 20 concurrent reservation attempts | Atomic consistency |
| DB-002 | 100 concurrent reservation attempts | No budget invariant violation |
| DB-003 | Transaction rollback | No partial financial state |

Database tests must verify:

- Transaction boundaries.
- Idempotency.
- Lock handling.
- Recovery after failure.
- No database lock held during Provider API waits.

## 6. Provider Mapping Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| MAP-001 | Usage field mapping | Correct normalized usage |
| MAP-002 | Missing request ID | Null preserved |
| MAP-003 | Error mapping | Correct normalized error |
| MAP-004 | Streaming usage | Usage captured when supported |

Each Provider mapping must identify:

- Official documentation source.
- SDK version.
- Field mapping.
- Verification date.
- Test evidence.

Unverified fields must remain explicitly marked as unverified.

## 7. Windows Workspace Security Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| WIN-001 | External symbolic link | Access rejected |
| WIN-002 | External junction | Access rejected |
| WIN-003 | Reparse point | Access rejected |
| WIN-004 | Mount point | Access rejected |
| WIN-005 | Parent path replacement during operation | Unsafe operation rejected |

Tests must validate actual filesystem behavior and opened file handles.

Path.resolve() checks alone are insufficient evidence.

## 8. Release Guard Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| REL-001 | Repeated canonical serialization | Identical output |
| REL-002 | Unicode normalization | Deterministic result |
| REL-003 | Windows path normalization | Deterministic manifest |
| REL-004 | Binary file hashing | Correct SHA-256 |
| REL-005 | Diff modification after approval | Approval invalidated |
| REL-006 | Approval data tampering | Approval rejected |
| REL-007 | Expired approval | Approval rejected |

## 9. Runner Security Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| RUN-001 | Absolute executable validation | Invalid paths rejected |
| RUN-002 | PATH injection | No unintended executable selected |
| RUN-003 | Argument and environment validation | Unauthorized values rejected |
| RUN-004 | Process-tree cleanup | Child processes terminated |
| RUN-005 | Execution timeout | Execution stopped safely |

Windows Job Object tests are mandatory before Runner activation.

## 10. API Authentication Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| API-001 | Default network binding | Loopback only |
| API-002 | Missing Admin token | Access denied |
| API-003 | Invalid Admin token | Access denied |
| API-004 | Secret masking | No secret exposure |

## 11. Provider Configuration Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| CFG-001 | Gemini disabled | No client or credentials required |
| CFG-002 | DeepSeek disabled | No client or credentials required |
| CFG-003 | Muse candidate disabled | No automatic activation |
| CFG-004 | Enabled Provider missing credentials | Explicit startup error |

## 12. Acceptance Gates

### Gate A: Budget Safety

- Atomic reservation.
- Idempotent settlement.
- Unknown cost preservation.
- Late usage reconciliation.

### Gate B: Provider Reliability

- Independent adapters.
- Streaming behavior.
- Cancellation.
- Retry classification.
- Usage normalization.

### Gate C: Workspace Security

- Path boundary enforcement.
- Windows link handling.
- Handle verification.
- TOCTOU testing.

### Gate D: Release Integrity

- Deterministic canonicalization.
- Diff hashing.
- Approval binding.
- Expiration checks.

### Gate E: Runner Safety

- Executable allowlist.
- Argument validation.
- Environment validation.
- Process-tree cleanup.

### Gate F: Operational Readiness

- Authentication.
- Secret protection.
- Configuration validation.
- Recovery testing.
- Audit logging.

## 13. Final Acceptance Criteria

AIMC may only receive GO status when:

1. All Critical and High defects are resolved.
2. All mandatory acceptance tests pass.
3. Actual execution evidence is recorded.
4. The seven core documents are consistent.
5. No unresolved security blockers remain.
6. Explicit user approval is obtained.

## 14. Current Test Status

**NOT EXECUTED**

**Overall Release Status: NO-GO**

This matrix defines required tests.

It does not represent completed testing or verified implementation.