# AIMC Master Specification Registry v0.1

> Status: DRAFT  
> Implementation: NOT IMPLEMENTED  
> Tests: NOT EXECUTED  
> Review: NOT INDEPENDENTLY REVIEWED  
> Baseline commit at drafting: `bb1affee7fa0f68a263ec393618c244f44d0a6b3`

## 1. Purpose

This registry is the index and traceability authority for AIMC architecture and engineering specifications. It does not itself approve proposals, grant permissions, prove implementation, or replace the owning module's specification.

A document's presence in Git does not imply that its decisions are accepted or its implementation is complete.

## 2. Status dimensions

Track these dimensions independently:

| Dimension | Values |
|---|---|
| Specification | DRAFT, IN_REVIEW, APPROVED, SUPERSEDED |
| Implementation | NOT_STARTED, IN_PROGRESS, IMPLEMENTED |
| Testing | NOT_RUN, PASS, FAIL, BLOCKED, INCONCLUSIVE |
| Security | NOT_ASSESSED, REVIEWING, APPROVED, REJECTED |
| Release | NO_GO, CONDITIONAL_GO, GO |

Only recorded evidence may change a status. A design draft is not an implementation; a model review is not an executed test; test PASS is not release approval.

## 3. Architecture domains

### 3.1 Core modules

| ID | Module | Priority | Owns |
|---|---|---|---|
| M01 | Workflow Engine | P0 | Workflow, task, step state |
| M02 | Persistent Memory | P0 | Knowledge, memory, evidence |
| M03 | Governance Engine | P0 | Policy decisions, approvals, permits |
| M04 | Observability | P0 | Events, metrics, traces |
| M05 | Provider & Model Orchestration | P0 | Model assignments, routing, orchestration |
| M06 | Runner & Workspace | P0 | Workspace metadata and controlled execution |
| M07 | Autonomous Research | P1 | Research process and findings |
| M08 | Business Discovery | P1 | Opportunity discovery and validation |
| M09 | Software Development Agent | P1 | Development workflow and artifacts |
| M10 | Self-Optimization | P2 | Optimization proposals and experiments |
| M11 | Ecosystem Intelligence | P2 | External AI ecosystem monitoring |
| M12 | Scheduler | P1 | Scheduled jobs and runs |
| M13 | Notification Center | P1 | Notifications and delivery state |
| M14 | Identity & Access Management | P0 | Principals, roles, permissions |
| M15 | Tool Registry | P0 | Tool definitions, versions, capabilities |
| M16 | Configuration Management | P0 | Formal configuration versions |
| M17 | Disaster Recovery & Backup | P0 | Backup and recovery jobs |
| M18 | Central Emergency Control | P0 | Emergency state and control actions |

Priorities are planning proposals, not authorization to implement or activate a module.

### 3.2 Shared infrastructure

API Gateway, Contract Registry, Database & Migration Manager, Audit Writer, Budget Manager, Provider Manager, Execution Gateway, Backup Coordinator and Quality Management provide shared capabilities. Their ownership boundaries are defined below and must not be duplicated by feature modules.

## 4. Single-authoritative-writer matrix

| Domain record | Authoritative owner |
|---|---|
| Workflow / Task / Step state | Workflow Engine |
| Knowledge / Memory / Evidence | Memory |
| Principal / Role / Permission | IAM |
| Policy Decision / Approval / Permit | Governance |
| Budget / Reservation / Ledger | Budget Manager |
| Model Assignment / Routing | Model Orchestrator |
| Provider Registry / Health | Provider Manager |
| Tool Definition / Version | Tool Registry |
| Formal Configuration Versions | Configuration Manager |
| API / Schema / Event Contract | Contract Registry |
| Workspace Metadata / Access Scope | Workspace Manager |
| Execution Result | Corresponding trusted executor; normalized operation outcome by Execution Gateway |
| Scheduled Job / Run | Scheduler |
| Notification / Delivery State | Notification Center |
| Audit Records | Audit Writer |
| Events / Metrics / Traces | Observability |
| Backup / Recovery Jobs | Backup Coordinator |
| Database Schema / Migration | Database Manager |
| Test Registry / Quality Gate | Quality Management |

A consumer may request or observe a state change, but must not become a second authoritative writer. Audit records are not mutable telemetry. Tool metadata is not authorization. A model role is not a system permission.

## 5. Model role baseline

- GPT: Planner and centralized decision recommendation integrator; not user approval authority.
- Gemini: Researcher.
- Claude: Builder.
- Grok: Reviewer.
- DeepSeek: Verifier.
- Muse: on-demand External Strategy Advisor; not a member of the fixed five-model execution team.

Model outputs and external content are untrusted data. Model consensus, review, verification or recommendation cannot grant permission or substitute for user approval.

## 6. Traceability chain

Every material requirement should link through:

`REQ → ADR → Module → API / Data / Contract → Security Control → Test → Implementation Evidence → Release`

Suggested identifiers:
- Requirement: `REQ-<DOMAIN>-NNN`
- Decision: `ADR-NNN`
- Module: `MOD-NNN` (retain existing Mxx aliases until mapping is complete)
- API: `API-<DOMAIN>-NNN`
- Data: `DATA-<DOMAIN>-NNN`
- Contract: `CTR-<DOMAIN>-NNN`
- Security: `SEC-<DOMAIN>-NNN`
- Test: `TEST-<DOMAIN>-NNN`
- Implementation: `IMPL-<DOMAIN>-NNN`
- Release: `REL-NNN`

Do not renumber legacy identifiers in place. Maintain an explicit old-ID to canonical-ID mapping, and do not claim deduplication until the full inventory has been checked.

## 7. Registry inventory

The following are intended registry documents. Paths are targets; their existence must be verified independently.

| Registry | Target path | Status |
|---|---|---|
| Master Specification | docs/registry/master-specification-registry.md | This document |
| ADR | docs/registry/adr-registry.md | Draft |
| Specification Conflict Audit | docs/registry/specification-conflict-audit.md | Draft |
| API | docs/registry/api-registry.md | Draft; schema audit pending |
| Data Model | docs/registry/data-model-registry.md | Draft; schema validation pending |
| Interface / Contract | docs/registry/interface-registry.md | Draft |
| Security Control | docs/registry/security-control-registry.md | Proposed |
| Test | docs/registry/test-registry.md | Proposed |
| Implementation | docs/registry/implementation-registry.md | Proposed |

## 8. Change control

For each normative change:
1. Create a change request and identify affected requirements, ADRs, modules and contracts.
2. Produce a reviewable diff and dependency impact assessment.
3. Validate schema and compatibility implications.
4. Obtain required independent review and explicit user approval where required.
5. Update the owning specification and traceability links.
6. Add or update regression tests and evidence references.
7. Record implementation and release states separately.

Changes to policy, budget ceilings, required roles, security permissions, provider dispatch, Runner execution, GitHub merge/release and external commitments require the applicable explicit authorization. This registry does not grant such authorization.

## 9. Known limitations

- The current registry is based on architecture material captured during design discussions, not a complete repository-wide audit.
- Some historical ADR and test/API identifiers are not fully inventoried.
- Full API request/response schemas, data-schema validation, contract compatibility checks and test evidence remain outstanding.
- Proposed module priorities and paths require review against the actual repository before file reorganization.
- No implementation or runtime capability is asserted by this document.

## 10. Acceptance criteria for this registry

- Every indexed item has an owner and status.
- Proposed and accepted decisions are distinguishable.
- Legacy identifiers remain traceable.
- No module has conflicting authoritative ownership.
- Requirements can be traced to tests and implementation evidence.
- Unverified items are explicitly marked rather than inferred.
