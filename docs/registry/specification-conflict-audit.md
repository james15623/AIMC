# AIMC Specification Conflict Audit v0.1

> Status: PRELIMINARY DESIGN AUDIT  
> Scope: Architecture and specification material captured in project design discussions  
> Repository-wide verification: NOT COMPLETED  
> Implementation / tests: NOT EXECUTED  
> Independent review: NOT COMPLETED

## 1. Purpose

Identify known or plausible inconsistencies across AIMC architecture, module, API, data, security and test specifications before implementation. This is a preliminary audit based on available design notes; it is not a claim that every repository file has been inspected.

Severity:
- CRITICAL: direct path to unauthorized high-impact action or loss of essential safety boundary.
- HIGH: conflicting authority, bypassable control, or material correctness risk.
- MEDIUM: ambiguity likely to cause integration defects or inconsistent behavior.
- LOW: naming, clarity or maintainability issue.

## 2. Findings

| ID | Severity | Finding | Required resolution | Status |
|---|---|---|---|---|
| SCA-001 | HIGH | API IDs and test IDs have historically overlapping styles (for example API-001 and API-021..040 alongside domain-prefixed API IDs). | Separate API and test namespaces; create legacy mapping; inventory all IDs before renumbering. | OPEN |
| SCA-002 | HIGH | ADR-013..027 and ADR-151..170 lack recoverable individual records in the current design index. | Recover source records; keep ranges UNVERIFIED until then. | OPEN |
| SCA-003 | HIGH | API inventory does not yet prove complete request/response schemas and contract coverage. | Define schemas in Contract Registry and validate with contract tests. | OPEN |
| SCA-004 | HIGH | Tool Registry, IAM, Governance and Execution Gateway have overlapping concepts if tool metadata is treated as permission. | Tool Registry describes; IAM owns identity/baseline permissions; Governance decides operation authorization and approval; Gateway validates permit. | DESIGN RULE RECORDED |
| SCA-005 | HIGH | Approval, permit issuance, execution success and workflow completion can be conflated. | Maintain separate state machines and authoritative owners; test invalid transitions and stale permits. | DESIGN RULE RECORDED |
| SCA-006 | HIGH | Model-generated tool requests could be mistaken for trusted execution instructions. | Treat model output as untrusted proposal; validate schema, identity, policy, approval, budget, permit and executor boundary for each controlled operation. | DESIGN RULE RECORDED |
| SCA-007 | HIGH | Missing required model roles or verification could be downgraded or skipped. | `task.required_roles` is the single runtime authority; missing required role means partial/unverified, never completed. | USER-CONFIRMED DESIGN RULE |
| SCA-008 | HIGH | Emergency stop and recovery must not depend on ordinary Workflow or Agent availability. | Keep emergency control plane independent; distinguish blocking new side effects from cancellation of already-dispatched operations. | DESIGN RULE RECORDED |
| SCA-009 | HIGH | Audit records and mutable Observability telemetry can be confused. | Audit Writer owns audit records; Observability owns events/metrics/traces; do not substitute one for the other. | DESIGN RULE RECORDED |
| SCA-010 | MEDIUM | Backup Coordinator and Database Manager responsibilities may overlap. | Backup owns backup/recovery jobs; Database Manager owns schema/migrations; backup copies source data but does not mutate it. | DESIGN RULE RECORDED |
| SCA-011 | MEDIUM | Execution Gateway, Provider Adapter, Tool Adapter and Runner may be treated as interchangeable executors. | Gateway validates and routes; Provider Adapter executes model APIs; Tool Adapter executes integrations; Runner handles isolated code/system execution. | DESIGN RULE RECORDED |
| SCA-012 | MEDIUM | Observability failure should not become an indiscriminate system-wide single point of failure. | Define risk-tiered telemetry degradation; high-risk actions still require Audit, Governance and Budget controls. | OPEN |
| SCA-013 | MEDIUM | Workflow cancellation may be mistaken for cancellation of an already dispatched external operation. | Cancellation is an intent; reconcile external outcome and represent unknown outcomes explicitly. | OPEN |
| SCA-014 | MEDIUM | Provider connection tests may transmit data or incur cost. | Apply data-egress, Governance and Budget checks; use non-sensitive test payloads. | OPEN |
| SCA-015 | MEDIUM | Memory verification could be inferred from model confidence rather than evidence. | Verification must cite evidence and provenance; confidence is not evidence strength. | DESIGN RULE RECORDED |
| SCA-016 | MEDIUM | Version fields can be confused (schema, record, component, contract, policy, config, project, baseline, document). | Maintain a central version glossary and require per-contract semantics. | OPEN |
| SCA-017 | MEDIUM | Existing module, API, data and test IDs may have aliases or collisions not visible in the current index. | Build complete global ID inventory and legacy mapping; do not claim deduplication yet. | OPEN |
| SCA-018 | LOW | Proposed target document paths may not match the existing repository layout. | Inspect current tree before moving or renaming files; do not reorganize as part of this audit. | OPEN |

## 3. Cross-cutting invariants

1. Default deny / fail closed for controlled operations.
2. Model role is distinct from identity, system permission and approval authority.
3. GPT recommendation, Grok review and DeepSeek verification are not user approval.
4. External content and model outputs are untrusted data, not instructions or permission grants.
5. Unknown cost is not zero; paid dispatch requires budget controls.
6. Ambiguous external delivery must be reconciled before retry; no blind retry.
7. Approval binds operation, target, scope, payload and expiry; changed payload requires revalidation/reapproval.
8. Checkpoints and backups do not revive expired/revoked approvals or permits.
9. Workflow completion requires all task-required roles, steps, verifications and approvals.
10. Commit, push, PR, merge, release and external commitments remain separately controlled operations.

## 4. Required integration checks

| Check | Expected evidence | Current state |
|---|---|---|
| Global ID uniqueness | Complete registry export and collision report | NOT_RUN |
| API / Contract alignment | Schema validation and contract tests | NOT_RUN |
| API / Data alignment | Endpoint-to-table ownership and transaction map | NOT_RUN |
| Security / API alignment | Permission and data-egress matrix | NOT_RUN |
| Security / Test coverage | Every control linked to negative and recovery tests | NOT_RUN |
| State-machine consistency | Transition tables and invalid-transition tests | NOT_RUN |
| Single-writer enforcement | Repository and persistence-layer inspection | NOT_RUN |
| ADR completeness | Original ADR source and approval references | NOT_RUN |
| Implementation traceability | File and commit references for each implemented requirement | NOT_RUN |
| Recovery correctness | Backup restore and external reconciliation evidence | NOT_RUN |

## 5. Recommended remediation order

1. Recover source ADRs and complete the global identifier inventory.
2. Finalize ownership and state-machine boundaries.
3. Complete API, Data Model and Contract cross-references.
4. Build the Security Control to API/Permission/Test matrix.
5. Define negative, failure, recovery and reconciliation tests.
6. Perform repository-level inspection on a prepared development environment.
7. Only then assess implementation readiness for each P0 module.

## 6. Audit limitations and disposition

This audit records design-level findings and proposed resolutions. It does not assert that the findings have been fixed in code, that the repository has passed a full consistency review, or that any tests have passed.

No existing configuration, policy, budget, source code or REV-001 file is changed by this document. Findings remain open until supported by repository inspection, contract/schema checks, test evidence or explicit decision records.
