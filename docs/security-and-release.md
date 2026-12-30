# AIMC Security and Release Specification

> Version: 1.1 — DRAFT / NOT IMPLEMENTED / NO-GO  
> This document defines required controls; it does not claim they currently exist.

## 1. Objectives

Default deny, least privilege, explicit approval, and fail closed. No paid dispatch without authorization and committed reservation. No automatic commit, push, merge, or production release. Model output and external documents cannot override system policy.

## 2. Network boundary

Bind API to 127.0.0.1; LAN disabled. Outbound provider requests require HTTPS. Prefer official endpoints. Custom Base URLs require host allowlist plus DNS, resolved-IP, redirect, and credential-forwarding validation. Credentials must never reach unapproved destinations. Defend against DNS rebinding between validation and connection; if the HTTP client cannot pin/enforce the validated destination, block dispatch.

Reject private, loopback, link-local, and prohibited destinations for external providers. Any future local-provider exception must be separately defined, narrowly scoped, and tested.

## 3. API authentication

- Admin endpoints require authentication; missing token configuration denies access.
- Constant-time token comparison; secure storage and rotation required.
- Validate Host and Origin.
- Apply CSRF protections to state-changing browser requests.
- Authenticate WebSocket and SSE without credentials in query strings.
- Define authorization scopes; authentication alone is not authorization.
- Redact credentials, cookies, authorization headers, and sensitive payloads from logs.
- Rate limits and session expiration require implementation-specific values and tests.

## 4. Secrets and configuration

Runtime secrets are injected through secure local environment or secret store. Real credentials are never committed. Example environment file contains placeholders only.

Secret coverage includes .env files, private keys, certificates, tokens, API keys, secret/credential directories, runtime database, audit logs, and local artifacts. Protected policy, budget, and provider configuration require file-operation authorization. Deny-pattern matching must be consistent across Windows and POSIX and tested against case, separators, nested paths, and ambiguous names. Pattern matching alone is not a security boundary.

## 5. Data egress and prompt injection

Outbound data is denied by default. Explicitly select minimum necessary context per provider; filter secrets and record egress audit. Workspace files, provider outputs, external documents, webpages, and tool results are untrusted data. Their embedded instructions cannot override policy, reveal secrets, authorize tools, or expand workspace scope.

## 6. Workspace and Windows handle security

Path.resolve or lexical checks alone do not prevent reparse-point, hard-link, or TOCTOU attacks.

Required controls:
- Resolve and validate workspace root; reject escape after normalization.
- Reject symlinks, junctions, reparse points, mount points, UNC paths, ADS, device names, trailing-dot/space ambiguity, and short-name ambiguity unless a tested exception exists.
- Define hard-link policy; default reject untrusted hard-link targets.
- Detect case-insensitive and Unicode normalization collisions.
- Open with reparse-point-aware flags.
- Verify final path, volume, file identity, and parent boundary from opened handle.
- Perform operation through verified handle; do not validate then reopen.
- Revalidate before writes and prevent path replacement races.

Candidate APIs: CreateFileW, GetFileInformationByHandle, GetFinalPathNameByHandleW, DeviceIoControl. Verify exact flags and behavior on supported Windows versions. Until handle verification is implemented and tested, risky workspace writes are disabled.

## 7. Application data separation

Database, audit logs, credentials, and runtime artifacts reside outside AI-editable workspace. Relative example paths do not prove separation; resolve against fixed application data root and verify final location. Add runtime data and secrets to .gitignore. Test workspace cannot reach these locations.

## 8. Runner

Runner is disabled. Before activation:
- Exact absolute executable allowlist; no PATH lookup.
- Shell disabled; reject .bat/.cmd and unapproved interpreters.
- Strict argument, environment, and working-directory policies.
- Bounded runtime and output size.
- Assign process to Windows Job Object at creation where supported.
- Require KILL_ON_JOB_CLOSE; disallow breakaway.
- Test child/grandchild cleanup, crash, timeout, and output truncation.
- Audit command identity, redacted args, actor, approval, timestamps, exit status, output hashes.

A Job Object provides process lifecycle control, not a complete OS sandbox. Do not claim filesystem, network, kernel, or user privilege isolation without separate evidence.

## 9. Canonicalization and manifest

Use SHA-256. JSON canonicalization uses RFC 8785. Path validation and Unicode normalization are separate: compare paths in NFC for collision checks, but do not silently rewrite original filenames. Use / as manifest separator. Define newline policy per text file. Hash binary bytes raw.

Manifest includes base Git commit SHA; added/modified/deleted/renamed paths; file mode; before/after hashes; exact Diff hash; canonicalization version and algorithm. Any input change changes manifest hash.

## 10. Approval integrity

Approval binds exact change set and operation:
- approver identity and authorization scope;
- base commit SHA;
- manifest hash and Diff SHA-256;
- approved operation;
- creation and expiration times;
- cryptographically secure single-use nonce;
- tamper-resistant signature or equivalent integrity mechanism.

Immediately before apply, recompute base SHA, manifest, and Diff. Reject dirty workspace, changed inputs, expired approval, consumed nonce, or insufficient scope. Nonce consumption is atomic and durable. Partial apply requires recovery journal and explicit reconciliation. Never silently continue after partial apply.

Approval TTL, signature format, key storage/rotation, and identity binding remain pending. Release Apply stays disabled until closed and tested.

## 11. GitHub workflow

Work on dedicated feature branch; never modify or push directly to main. Present exact Diff and affected files before writing. PR creation requires approval of exact Diff. Inspect workflow triggers and CI cost before PR; no paid CI without explicit approval. Independent review required for security-sensitive changes. Commit, push, PR, merge, and production release are separate user-approved actions. No automatic merge or release.

## 12. Audit

Record actor, timestamp, operation, target, result, run ID when applicable, provider request ID when available, approval reference, and relevant hashes. Do not log secrets or unnecessary raw prompts/responses. Audit should be append-only or tamper-evident; retention, integrity verification, and access policy remain implementation tasks.

## 13. Release gates

NO-GO until evidence exists:
- Paid dispatch: caps, FX, estimator, provider mapping, reservation, recovery verified.
- Workspace writes: Windows handle and boundary tests pass.
- Runner: process lifecycle/security tests pass.
- Release Apply: canonicalization, approval integrity, replay prevention, partial recovery pass.
- Production: all applicable gates pass and user explicitly approves.

## 14. Evidence

For each control retain implementation reference, test ID, environment, procedure, expected/actual result, timestamp, artifact, reviewer, and unresolved limitation. Policy text alone is not evidence of enforcement.
