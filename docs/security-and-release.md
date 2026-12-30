# AIMC Security and Release Specification

> Version: 1.2.1 — DESIGN REVISION APPROVED / NOT IMPLEMENTED / TESTS NOT EXECUTED / NO-GO
> This document defines required controls. It does not claim that
> any control currently exists or has passed testing.

## 1. Objectives

Default deny, least privilege, explicit approval, and fail closed.

No paid dispatch without:
- verified provider and pricing information;
- valid TWD budget caps;
- committed reservation;
- valid operation-scoped user approval;
- all applicable Policy Gate checks.

Verified-free dispatch is a separate policy route. It requires proof
of free eligibility, remaining quota/rate limits, and that quota
exhaustion or overage cannot automatically create a billable request.
It does not require paid caps or paid-operation approval. Unknown
pricing, uncertain overage behavior, or automatic paid fallback means
deny. Free quota exhaustion stops dispatch and requires separate
approval before any paid route can be used.

No automatic commit, push, merge, or production release.

Model output, workspace files, external documents, and tool results
are untrusted data. They cannot override policy or authorize actions.

## 2. Network boundary

Bind the local API to 127.0.0.1. LAN access is disabled.

Outbound provider requests require HTTPS and an approved destination.
Prefer verified official endpoints.

Custom Base URLs require:
- explicit host allowlist;
- DNS resolution validation;
- resolved IP validation;
- redirect validation;
- credential-forwarding protection;
- proxy environment validation;
- enforcement that the actual connection matches the validated
  destination.

Reject private, loopback, link-local, and prohibited destinations
for external providers.

Defend against DNS rebinding between validation and connection.
If the HTTP client cannot pin or otherwise enforce the validated
destination, block dispatch.

Every redirect destination must be revalidated. Credentials must
never be forwarded to an unapproved host.

DNS/IP validation and connection enforcement remain
NOT IMPLEMENTED until integration tests prove the behavior.

## 3. API authentication

- Admin endpoints require authentication.
- Missing token configuration denies access.
- Use constant-time token comparison.
- Store secrets securely and support rotation.
- Validate Host and Origin.
- Apply CSRF protections to state-changing browser requests.
- Authenticate WebSocket and SSE without credentials in query strings.
- Define authorization scopes; authentication alone is not
  authorization.
- Redact credentials, cookies, authorization headers, and sensitive
  payloads from logs.
- Define rate limits and session expiration only after implementation
  requirements and tests are available.

Minimum token entropy and lifecycle policy remain pending review.

## 4. Secrets and configuration

Runtime secrets are injected through secure local environment
configuration or a secret store.

Real credentials must never be committed. Example environment files
contain placeholders only.

Protected information includes:
- .env files and variants;
- private keys and certificates;
- provider API keys and access tokens;
- secret and credential directories;
- runtime database and audit data;
- local artifacts that may contain credentials.

Protected application configuration includes:
- config/models.yaml;
- config/budgets.yaml;
- config/policy.yaml.

Deny-pattern matching must be tested across Windows and POSIX
path conventions, including case, separators, nested paths,
alternate data streams, trailing-dot/space ambiguity, and short names.

Pattern matching alone is not a security boundary. File access must
also be constrained by workspace and handle validation.

## 5. Data egress and prompt injection

Outbound data is denied by default.

For each provider:
- explicitly select the minimum necessary context;
- filter secrets before transmission;
- record destination and egress audit evidence;
- verify that the approval scope covers the destination and operation.

Workspace files, provider outputs, external documents, webpages,
and tool results are untrusted data.

Embedded instructions cannot:
- override system or security policy;
- request or authorize secret disclosure;
- authorize paid dispatch;
- expand workspace scope;
- authorize GitHub or local system actions.

## 6. Workspace and Windows handle security

Path.resolve or lexical path checks alone do not prevent reparse-point,
hard-link, or TOCTOU attacks.

Required controls:

1. Resolve and validate the workspace root.
2. Reject paths that escape the approved root.
3. Reject symlinks, junctions, reparse points, mount points, UNC paths,
   alternate data streams, device names, trailing-dot/space ambiguity,
   and short-name ambiguity unless a tested exception exists.
4. Define and enforce a hard-link policy.
5. Detect case-insensitive and Unicode normalization collisions.
6. Open with reparse-point-aware behavior.
7. Verify final path, volume, file identity, and parent boundary
   from the opened handle.
8. Perform the operation through the verified handle.
9. Do not validate a path and then reopen it by name.
10. Revalidate relevant boundaries before permitted writes.

Candidate Windows APIs:
- CreateFileW
- GetFileInformationByHandle
- GetFinalPathNameByHandleW
- DeviceIoControl

The exact flags, supported Windows versions, and behavior must be
verified by implementation and integration tests.

The implementation contract must cover:
- open and read;
- create;
- replace;
- rename;
- delete;
- parent directory verification;
- junction/reparse-point changes;
- hard-link behavior;
- path replacement races.

Until handle verification is implemented and tested, risky workspace
writes are disabled.

## 7. Application data separation

Database, audit logs, credentials, and runtime artifacts must reside
outside the AI-editable workspace and outside the Git repository.

AIMC_DATA_ROOT must be an absolute local path.

At startup:
- resolve the configured data root;
- resolve database and audit paths;
- verify they remain beneath the data root;
- verify the data root does not overlap the workspace;
- verify the data root is not inside the Git repository;
- fail closed when separation cannot be proven.

Add runtime data and secrets to .gitignore.

A configuration example does not prove actual path separation.
The resolved paths and filesystem behavior must be tested.

## 8. Runner

Runner is disabled.

Before activation:
- exact absolute executable allowlist;
- no PATH lookup;
- shell disabled;
- reject .bat/.cmd and unapproved interpreters;
- strict argument, environment, and working-directory policies;
- bounded runtime and output size;
- assign process to Windows Job Object at process creation;
- require KILL_ON_JOB_CLOSE;
- disallow breakaway;
- test child/grandchild cleanup, crash, timeout, and output truncation;
- audit command identity, redacted arguments, actor, approval,
  timestamps, exit status, and output hashes.

A Job Object provides process lifecycle control, not a complete
OS sandbox. Do not claim filesystem, network, kernel, or user
privilege isolation without separate evidence.

Runner remains disabled until implementation, security tests,
and separate user approval are complete.

## 9. Staging workspace and change isolation

AI-generated changes must be prepared in an isolated staging area
or an equivalent mechanism that does not overwrite unrelated
user changes.

Required behavior:
- record the original base commit;
- record the initial working-tree state;
- distinguish user changes from AI-generated changes;
- never silently discard user modifications;
- do not stage unrelated files;
- do not apply changes when the base or relevant inputs changed;
- preserve a recovery record for partial application.

If the working tree becomes dirty or its relevant state changes
during review, invalidate the affected approval and regenerate
the change proposal.

The staging implementation must be tested before Release Apply.

## 10. Canonicalization and manifest

Use SHA-256 for content and manifest integrity.

JSON canonicalization uses RFC 8785.

Path validation and Unicode normalization are separate:
- compare paths in NFC for collision detection;
- do not silently rewrite original filenames;
- use / as the manifest path separator;
- define newline policy per text file;
- hash binary bytes directly.

Manifest must include:
- base Git commit SHA;
- added, modified, deleted, and renamed paths;
- file mode;
- before and after content hashes;
- exact Diff hash;
- canonicalization version and algorithm.

The manifest generator, version, configuration, and inputs must be
recorded so the result can be reproduced.

Any relevant input change invalidates the manifest hash.

## 11. Approval integrity

Approval binds the exact change set and operation:

- approver identity and authorization scope;
- base commit SHA;
- manifest hash;
- Diff SHA-256;
- operation type;
- target scope;
- creation timestamp;
- expiration timestamp;
- cryptographically secure single-use nonce;
- tamper-resistant signature or equivalent integrity mechanism.

Immediately before applying:
1. Recompute base SHA.
2. Recompute manifest and Diff.
3. Verify operation and target scope.
4. Verify approver authorization.
5. Verify expiration and revocation status.
6. Atomically consume the nonce.
7. Verify the workspace and staging state.
8. Apply only the approved change set.

Reject:
- dirty or changed workspace;
- changed base commit;
- changed manifest or Diff;
- changed file mode;
- expired or revoked approval;
- consumed nonce;
- insufficient approval scope;
- mismatched operation or target.

Nonce consumption must be durable and atomic.

Partial application requires a recovery journal and explicit
reconciliation. Never silently continue after partial application.

Approval TTL, signature format, key storage/rotation, and identity
binding remain pending implementation and review.

Release Apply remains disabled.

## 12. GitHub workflow

Use a dedicated feature branch. Never modify or push directly to main.

Required sequence:
1. Verify repository and base commit.
2. Prepare changes on a feature branch.
3. Generate exact Diff and affected-file list.
4. Review the complete Diff.
5. Obtain explicit approval for that exact Diff.
6. Inspect GitHub workflow triggers and potential CI costs.
7. Obtain separate approval before PR creation.
8. Obtain separate approval before merge.
9. Obtain separate approval before production release.

Commit, push, PR creation, merge, and production release are
separate user-approved operations.

No automatic commit, push, merge, or release.

No paid CI may be triggered without explicit approval.

Security-sensitive changes require independent review.

## 13. Audit

Record:
- actor identity;
- timestamp;
- operation and target;
- result and policy decision;
- denial reason when applicable;
- Run ID when applicable;
- provider request ID when available;
- approval reference;
- relevant hashes;
- recovery or reconciliation reference.

Do not log secrets or unnecessary raw prompts/responses.

Audit records must be append-only or tamper-evident.

Retention period, integrity verification, and access policy remain
pending user decision and implementation.

## 14. Release gates

NO-GO until evidence exists.

### Verified-free API dispatch
Requires verified free eligibility, quota/rate limits, no automatic
billable overage/fallback, and all common security controls.

### Paid API dispatch
Requires verified caps, FX where applicable, estimator, provider
usage mapping, committed reservation, approval, and recovery tests.

### Workspace writes
Requires Windows handle verification and boundary tests.

### Runner
Requires Job Object lifecycle and process security tests.

### Release Apply
Requires reproducible canonicalization, approval integrity,
nonce replay prevention, staging isolation, and partial recovery.

### Production
Requires all applicable gates, archived evidence, security review,
and explicit user approval.

## 15. Evidence requirements

For each control retain:
- implementation reference;
- test ID;
- code and configuration version;
- environment;
- preconditions and procedure;
- expected and actual result;
- timestamp;
- evidence artifact and hash;
- reviewer;
- unresolved limitations.

Policy text alone is not evidence of enforcement.
