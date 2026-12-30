# AIMC Security and Release Specification

**Version:** 1.0  
**Status:** Design Baseline Candidate  
**Implementation Status:** Not Implemented

## 1. Security Principles

AIMC follows these principles:

- Deny by default.
- Least privilege.
- Explicit user approval.
- Fail closed.
- Auditable operations.
- No implicit trust between providers.

## 2. Network Security

Default network binding:

- Host: 127.0.0.1
- LAN access: disabled

LAN access must remain disabled unless explicitly configured and approved.

Configuration conflicts must fail closed.

## 3. Authentication

Administrative endpoints require authentication.

Requirements:

- Missing token: deny access.
- Invalid token: deny access.
- Token comparison: constant-time comparison.
- Token source: environment variable or secure secret store.
- Token rotation: required.
- Authentication failures must be logged without exposing secrets.

## 4. Secret Management

Secrets must never be committed to Git.

Sensitive files include:

- .env
- .env.*
- *.pem
- *.key
- secrets/

Sensitive values must be redacted from logs and error messages.

## 5. Workspace Path Security

All file operations must validate paths against the approved workspace root.

Basic requirements:

- Resolve paths before use.
- Verify paths remain inside workspace_root.
- Reject external symbolic links.
- Reject Windows junctions.
- Reject reparse points.
- Reject mount points.
- Revalidate paths before writing.

Path.resolve() alone is insufficient to eliminate TOCTOU risks.

### Windows Handle Verification

Candidate Windows APIs:

- CreateFileW
- GetFileInformationByHandle
- GetFinalPathNameByHandleW
- DeviceIoControl

These APIs require implementation-specific validation.

Current status: NOT IMPLEMENTED.

The implementation must verify the actual opened file handle and its final path.

A path check performed before opening a file must not be treated as proof that the later file operation is safe.

### Path Collision Rules

- Case collisions: reject.
- Unicode normalization: NFC.
- Unicode collisions: reject.
- Symlink targets outside workspace: reject.

These rules require dedicated Windows filesystem tests.

## 6. Runner Security

Runner remains disabled until all required security tests pass.

Requirements:

- shell=False.
- Absolute executable paths only.
- PATH-based executable lookup disabled.
- Executable allowlist required.
- Argument allowlist required.
- Environment variable allowlist required.
- Execution timeout required.
- Output size limit required.

### Process Management

Current mode:

process_managed_only

Windows Job Object integration is required for reliable process-tree management.

Job Object implementation status: NOT IMPLEMENTED.

A process-managed execution environment must not be described as a complete OS sandbox.

## 7. Canonicalization and Hashing

Release Guard must generate deterministic representations of approved changes.

Requirements:

- UTF-8 encoding.
- Deterministic object key ordering.
- Reject NaN and Infinity.
- Preserve null values.
- Unicode normalization: NFC.
- Normalize path separators to /.
- Define newline handling explicitly.
- Hash binary files using raw SHA-256.

RFC 8785 does not automatically perform Unicode NFC/NFD normalization.

Unicode normalization and JSON canonicalization must therefore be separate, explicitly defined stages.

The implementation must use a verified canonicalization library or a strictly specified equivalent.

## 8. Change Manifest

The release manifest must include:

- Added files.
- Modified files.
- Deleted files.
- Renamed files.
- File mode information.
- Base reference.
- Diff SHA-256.

Symlinks must be rejected unless a separately approved policy explicitly supports them.

File mode values must use a normalized representation.

## 9. Approval Contract

Approval must bind to:

- base_ref
- change manifest
- diff_sha256
- approver identity
- approval timestamp
- expiration timestamp

Default approval TTL:

1800 seconds.

Approval must be revalidated immediately before applying changes.

Any change to the approved Diff invalidates the approval.

Expired approvals must be rejected.

## 10. Git and Release Permissions

The following actions require explicit user approval:

- Applying code changes.
- Git commit.
- Git push.
- Production release.

Automatic execution is disabled by default.

No approval may be inferred from previous unrelated approvals.

## 11. Audit Logging

Audit records should preserve:

- Actor identity.
- Run ID.
- Operation.
- Timestamp.
- Approval reference.
- Change manifest hash.
- Operation result.

Secrets, API keys, authentication tokens, and sensitive payloads must not appear in logs.

Provider request IDs may be null when unavailable.

## 12. Release Gate

Release must be blocked when:

- Critical defects remain unresolved.
- High-severity defects remain unresolved.
- Diff hash verification fails.
- Approval is missing or expired.
- Base reference has changed.
- Required security tests fail.
- Required acceptance evidence is missing.

## 13. Current Release Decision

**NO-GO**

The following capabilities remain unimplemented or unverified:

- Windows handle-level path verification.
- Windows Job Object process management.
- Canonical JSON implementation.
- Unicode and path collision testing.
- Approval verification implementation.
- Full release acceptance tests.

This document defines intended security requirements.

It does not claim that these security controls have already been implemented or independently verified.