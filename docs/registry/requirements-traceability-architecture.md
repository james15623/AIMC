# AIMC Requirements Traceability Architecture v0.1

> Status: DRAFT  
> Baseline branch: `docs/aimc-v1.2.2-role-sync`  
> Baseline commit: `3fe0b3a60789aad39ef8d9f064606760335955f1`  
> Scope: Requirements, architecture and cross-registry traceability design  
> Implementation: NOT IMPLEMENTED  
> Tests: NOT EXECUTED  
> Independent review: NOT COMPLETED  
> Release: NO-GO for paid dispatch, Runner, Release Apply, merge and production

## 1. Purpose

The Requirements Traceability System (RTS) provides a governed, version-aware relationship map across AIMC requirements, architecture decisions, modules, interfaces, data, security controls, tests, implementation evidence and release records.

Its purpose is to answer, for every requirement:

1. Why does this requirement exist, and what is its authoritative source?
2. Which approved architecture decisions govern its design?
3. Which module owns its behavior?
4. Which APIs, internal contracts and data domains are affected?
5. Which security controls constrain it?
6. Which tests verify it, and where is the execution evidence?
7. Which exact implementation version or commit realizes it?
8. Which acceptance and release gates have been satisfied?

Traceability is a management and integrity capability. It is not a second policy engine, test runner, configuration authority, approval system, source-code authority or release controller.

A complete traceability record does not prove implementation correctness. A passing test does not independently authorize release.

## 2. Architectural position

RTS is a cross-cutting foundation capability, proposed as a P0 design priority because AIMC already spans many modules and registries. P0 means foundational priority; it does not mean every advanced capability must be implemented before other safe development can proceed.

RTS consists of:

- Requirements Registry — requirement identity, statement, source, owner, lifecycle and versions.
- Traceability Link Manager — typed, version-aware links between authoritative records.
- Coverage & Gap Analyzer — missing, stale, invalid and orphan relationship detection.
- Change Impact Analyzer — identifies affected requirements, contracts, controls, tests and implementation evidence.
- Acceptance Link Manager — connects acceptance criteria to verification evidence without owning test execution.
- Traceability Reporting — coverage snapshots, impact reports and review exports.

RTS may read from other registries through documented interfaces. It must not write or redefine records owned by those registries.

## 3. Authority and ownership boundaries

| Information domain | Authoritative owner | RTS responsibility |
|---|---|---|
| Requirement records and lifecycle | Requirements Registry / RTS | Own |
| Architecture decisions | ADR Registry | Reference only |
| Module definitions and ownership | Master Specification / Module Registry | Reference only |
| API and interface contracts | Contract Registry / API Registry | Reference only |
| Data models and schema ownership | Data Model Registry | Reference only |
| Security policy | `config/policy.yaml` and its governed policy process | Reference controls and versions only |
| Security-control traceability | Security Control Traceability Matrix | Link and report |
| Test definitions and execution results | Quality Management / Test Registry | Reference only |
| Test evidence and quality-gate decisions | Evidence Manager / Quality Management | Reference only |
| Source code and implementation commits | Git repository | Reference exact paths, commits and hashes |
| Formal configuration versions | Configuration Manager | Reference only |
| Audit records | Audit Writer | Request references; never mutate |
| Release decisions and release evidence | Release Readiness / Governance | Reference only |

No copied field inside RTS may become a competing source of truth. If an external record cannot be resolved, the link is marked unresolved or stale; RTS must not invent a replacement record.

## 4. Traceability object taxonomy

The following object classes are conceptual registry domains. Their existing identifier formats and owners remain authoritative.

| Class | Meaning | Canonical source |
|---|---|---|
| REQ | Functional, non-functional, security, operational or compliance requirement | Requirements Registry |
| ADR | Architecture decision and rationale | ADR Registry |
| MOD | Module responsibility, boundary and dependency | Master Specification / Module Registry |
| API / CTR | API endpoint or interface contract | API Registry / Contract Registry |
| DATA | Data domain, entity, schema and ownership | Data Model Registry |
| SEC | Security control and policy mapping | Canonical policy plus Security Control Traceability Matrix |
| TEST | Test definition, suite and execution reference | Quality Management / Test Registry |
| EVID | Test or acceptance evidence | Evidence Manager |
| IMPL | Source path, symbol, artifact, commit or implementation version | Git / build artifact registry |
| REL | Quality gate, release readiness and release record | Quality Management / Governance |
| CFG | Formal configuration version and snapshot | Configuration Manager |
| RISK | Defect, threat, assumption or accepted risk | Defect / Risk Management owner |

RTS may store a typed reference to any of these objects. It must not create a second independent identifier namespace for an existing object class.

## 5. Traceability relationship model

### 5.1 Required relationship types

| Relationship | Meaning |
|---|---|
| derived_from | Requirement originates from or refines a source |
| justified_by | Design is justified by an architecture decision |
| allocated_to | Requirement is assigned to an owning module |
| exposed_by | Requirement is exposed through an API or contract |
| persisted_by | Requirement depends on a data entity or schema |
| constrained_by | Requirement is constrained by a security control or policy |
| verified_by | Requirement is verified by a test definition |
| evidenced_by | Requirement or acceptance criterion is supported by evidence |
| implemented_by | Requirement is realized by a code/artifact reference |
| accepted_by | Requirement has an acceptance decision reference |
| released_in | Requirement is included in a governed release record |
| depends_on | Requirement depends on another requirement or capability |
| supersedes | A new record replaces an earlier record |
| impacts | A change affects another record |
| mitigated_by | A risk is mitigated by a control or implementation |

Relationship direction and cardinality must be explicit. Many-to-many links are expected. A relationship must never imply approval, permission, test success or release authorization.

### 5.2 Traceability chain

The preferred end-to-end chain is:

`REQ → ADR → MOD → API/CTR → DATA → SEC → TEST → EVID → IMPL → REL`

This is a reference path, not a requirement that every record must have every link. For example, a documentation-only requirement may have no runtime API or data schema. The registry must support justified N/A values with rationale, rather than forcing artificial links.

### 5.3 Link integrity

Every link must record:

- source object type and identifier;
- target object type and identifier;
- relationship type;
- source and target version or immutable revision where available;
- link status;
- rationale or mapping note;
- creator and creation time;
- review/approval reference when the relationship itself is controlled;
- supersession or invalidation reference when applicable.

Links must resolve to a known authoritative object. Deleted, renamed, superseded or inaccessible targets must be marked unresolved/stale; the historical link must remain auditable.

## 6. Requirement record model

A requirement record should include:

| Field | Purpose |
|---|---|
| requirement_id | Stable, globally unique identifier |
| title | Short requirement name |
| statement | Atomic, testable requirement |
| rationale | Why the requirement exists |
| category | Functional, performance, security, reliability, usability, operational, compliance or business |
| priority | Critical, High, Medium or Low |
| source_refs | Authoritative source references and versions |
| owner | Responsible module/team or role |
| lifecycle_status | Requirement lifecycle |
| approval_status | Separate governance approval state |
| acceptance_criteria | Observable and testable outcomes |
| traceability_links | Typed references to other registries |
| assumptions | Explicit assumptions |
| constraints | Technical, policy or operational constraints |
| risk_refs | Related risks or defects |
| version | Requirement record version |
| created_at / updated_at | UTC timestamps |
| change_reason | Reason for each material change |

Requirements should be atomic: one record should express one independently reviewable obligation where practical. Compound requirements must be split when their acceptance criteria can pass or fail independently.

### 6.1 Illustrative record (not a registered requirement)

```yaml
requirement:
  requirement_id: "UNASSIGNED"
  title: "Controlled operation authorization"
  statement: "A controlled operation must be authorized before any external side effect."
  rationale: "Prevent unauthorized provider, tool, runner or release actions."
  category: "SECURITY"
  priority: "CRITICAL"

  source_refs:
    - registry: "security-policy"
      object_id: "config/policy.yaml"
      version: "1.2.1"

  owner:
    module: "Governance"
    status: "PROPOSED"

  lifecycle_status: "DRAFT"
  approval_status: "NOT_APPROVED"

  acceptance_criteria:
    - "The authoritative policy decision is evaluated before dispatch."
    - "A denied operation produces no external side effect."
    - "The decision and denial reason are auditable."

  traceability_links:
    adr_refs: []
    module_refs: []
    api_refs: []
    data_refs: []
    security_refs: []
    test_refs: []
    implementation_refs: []
    release_refs: []

  verification:
    status: "NOT_RUN"
    evidence_refs: []

  metadata:
    created_at: null
    updated_at: null
    record_version: 1
```

The example uses `UNASSIGNED` deliberately. No formal REQ identifier is allocated in this design document.

## 7. Requirement lifecycle and state separation

Proposed requirement lifecycle:

- DISCOVERED
- ANALYZING
- DRAFT
- IN_REVIEW
- APPROVED
- IMPLEMENTING
- VERIFYING
- ACCEPTED
- RELEASED
- DEFERRED
- REJECTED
- SUPERSEDED
- CANCELLED

These states describe requirement lifecycle only. They do not replace Workflow, Test Run, Approval, Permit, Implementation, Configuration or Release states.

The following dimensions must remain separate:

| Dimension | Example states | Authority |
|---|---|---|
| Requirement lifecycle | DRAFT, APPROVED, ACCEPTED | Requirements Registry |
| Governance approval | PENDING, APPROVED, DENIED, EXPIRED, REVOKED | Governance |
| Implementation | NOT_STARTED, IN_PROGRESS, IMPLEMENTED | Implementation evidence / project process |
| Verification | NOT_RUN, PASS, FAIL, BLOCKED, INCONCLUSIVE | Quality Management |
| Release readiness | GO, CONDITIONAL_GO, NO_GO, NOT_ASSESSED | Quality Management / Governance |

An approved requirement is not necessarily implemented. An implemented requirement is not necessarily verified. A verified requirement is not necessarily released.

## 8. Coverage and gap analysis

### 8.1 Required integrity checks

RTS should detect at least:

- Requirement without an authoritative source.
- Approved requirement without a responsible owner.
- Critical/High requirement without acceptance criteria.
- Requirement with no justified module allocation.
- Architecture decision without affected requirement or explicit rationale.
- Module with no linked requirement or approved platform-enabler rationale.
- API/contract with no owning module or source requirement.
- Data entity with unclear authoritative owner.
- Security-sensitive requirement without security-control mapping.
- Approved requirement without verification definition.
- Test reference that does not resolve in the Test Registry.
- PASS status without an evidence reference or authoritative result.
- Implementation reference without exact repository, path and commit/version.
- Release claim without release-readiness evidence.
- Link to superseded or unavailable object.
- Circular or contradictory dependency.
- Conflicting versions across linked records.
- Requirement marked N/A without documented rationale.
- Change affecting a record without an impact-analysis result.

### 8.2 Orphan semantics

An orphan is a record with a missing or invalid required relationship, not simply a record with no inbound link.

Some objects legitimately have no direct requirement link, such as shared infrastructure, internal technical debt or exploratory research. Such records must be explicitly classified as platform enablers, maintenance items or exploratory work and have a rationale.

### 8.3 Coverage metrics

A coverage snapshot may report:

- source coverage;
- ownership coverage;
- architecture-decision coverage;
- interface/data coverage;
- security coverage;
- verification coverage;
- evidence completeness;
- implementation traceability;
- release traceability;
- unresolved/stale link counts.

Coverage must be computed against the applicable requirement category and lifecycle state. N/A is excluded only when a reviewer-approved rationale exists.

A weighted score may be used for planning, but it must never override a mandatory security, quality or release gate. The metric is a completeness indicator, not a probability of correctness.

## 9. Change impact analysis

When a requirement, ADR, module, API, data schema, policy control, test contract or implementation reference changes, RTS should identify all linked and transitively affected records.

### 9.1 Analysis process

1. Receive a change proposal or immutable change reference.
2. Resolve the changed object and exact version.
3. Traverse direct and transitive traceability links.
4. Classify affected requirements, modules, contracts, data, controls, tests and release records.
5. Detect stale references, dependency conflicts and unverified assumptions.
6. Recommend regression tests and required reviews.
7. Produce an impact report with evidence and confidence limitations.
8. Submit the report to the authorized change workflow.
9. Preserve the report and decision reference in audit history.

### 9.2 Impact categories

- DIRECT — directly linked to the changed object.
- TRANSITIVE — depends on a directly affected record.
- CONTRACT_BREAKING — compatibility may be broken.
- SECURITY_REASSESSMENT — policy/control behavior may change.
- DATA_MIGRATION — stored data or schema compatibility may change.
- TEST_INVALIDATION — prior evidence may no longer apply.
- RELEASE_REASSESSMENT — release readiness must be recalculated.
- INFORMATIONAL — related but no known behavior impact.

Impact analysis is advisory. It cannot approve a change, alter policy, waive tests or execute deployment.

### 9.3 Evidence invalidation

A test result or acceptance record must be reassessed when its referenced implementation, configuration, contract, policy or environment changes in a way that invalidates its assumptions. RTS may flag potentially stale evidence; Quality Management decides whether a rerun is required and owns the new test result.

## 10. Version and identity rules

- Reuse the canonical identifier of the referenced registry.
- Do not mint a second ID for an ADR, API, test, module, data entity, security control or commit.
- Requirement IDs must be globally unique within the Requirements Registry and immutable after assignment.
- Never reuse a retired identifier.
- Preserve legacy IDs and aliases with explicit mappings; do not silently renumber.
- Distinguish object identity from object version.
- Prefer immutable Git commit SHA, content hash or registry version for evidence binding.
- A branch name alone is not an immutable implementation reference.
- A mutable document title alone is not sufficient evidence identity.
- Version semantics must follow the owning registry's version policy.

The global identifier registry remains the authority for cross-domain ID conventions and legacy mappings. This document does not reserve new ID ranges.

## 11. Data architecture

RTS is a logical domain within AIMC's modular-monolith architecture. It may initially use the existing SQLite strategy, subject to Database Manager rules and module-owned repository boundaries.

Proposed logical tables:

| Table | Responsibility |
|---|---|
| requirements | Current requirement identity and summary |
| requirement_versions | Immutable requirement history |
| requirement_sources | Source references and provenance |
| traceability_links | Typed cross-registry relationships |
| traceability_link_versions | Relationship history |
| acceptance_criteria | Requirement acceptance statements |
| acceptance_results | Acceptance decision references |
| coverage_snapshots | Point-in-time coverage results |
| traceability_gaps | Detected missing/stale relationships |
| impact_analysis_runs | Change-impact analysis metadata |
| impact_analysis_results | Affected records and impact classifications |
| requirement_reviews | Review references and outcomes |
| requirement_approval_refs | References to Governance decisions |

Rules:

- RTS owns only its requirement and traceability domain records.
- External registry objects are referenced, not duplicated as authoritative copies.
- Historical approved requirement versions and link changes must remain auditable.
- Cross-module references should normally be logical references; do not create broad cross-domain write privileges.
- Use transactions for requirement-version and link updates.
- Use optimistic concurrency or equivalent protection against lost updates.
- Enforce unique IDs, valid relationship types and referential checks.
- Avoid SQLite floating-point arithmetic for financial or other exact-value domains; those remain outside RTS ownership.
- Audit events are written through Audit Writer, not stored as a substitute audit log in RTS.

## 12. API design outline

Proposed API surface, subject to Contract Registry review:

| API | Purpose |
|---|---|
| `GET /api/v1/requirements` | Search/list requirements |
| `POST /api/v1/requirements` | Create a draft requirement |
| `GET /api/v1/requirements/{requirement_id}` | Read a requirement |
| `PATCH /api/v1/requirements/{requirement_id}` | Propose/update a draft or permitted field |
| `GET /api/v1/requirements/{requirement_id}/traceability` | Read its traceability graph |
| `GET /api/v1/traceability/coverage` | Read coverage snapshots |
| `GET /api/v1/traceability/gaps` | Read detected gaps |
| `POST /api/v1/traceability/links` | Propose a traceability link |
| `GET /api/v1/traceability/impact-analysis/{analysis_id}` | Read an impact report |
| `POST /api/v1/traceability/impact-analysis` | Request impact analysis |
| `GET /api/v1/traceability/orphans` | Read orphan/unlinked records |
| `GET /api/v1/traceability/objects/{type}/{id}` | Resolve an authoritative reference |

API IDs must be assigned by the canonical API Registry after identifier reconciliation. The paths above are proposals, not registered endpoints.

Write operations require authenticated identity, IAM authorization, schema validation, audit and applicable Governance controls. A model-generated requirement or link is a proposal only. It cannot approve itself or trigger a privileged operation.

## 13. Integration with AIMC modules

| Module / infrastructure | Integration |
|---|---|
| Workflow Engine | May create traceability review or impact-analysis tasks; remains owner of workflow state |
| Persistent Memory | May retrieve relevant knowledge; memory records do not become approved requirements automatically |
| Governance | Owns approvals and permits; RTS references decisions |
| Observability | Receives operational metrics; RTS does not own telemetry |
| Model Orchestrator | May delegate requirement analysis to models; model outputs remain untrusted proposals |
| Autonomous Research | May submit sourced candidate requirements; provenance and review required |
| Business Discovery | May submit validated customer needs as candidate requirements; evidence strength retained |
| Software Development Agent | Consumes approved requirements and links implementation proposals |
| Self-Optimization | May recommend requirement or coverage improvements; cannot silently alter approved requirements |
| Ecosystem Intelligence | May submit external technology-driven requirement proposals with source/version evidence |
| Quality Management | Owns test definitions, runs, evidence and quality gates |
| Contract Registry | Owns API/schema/event contracts and compatibility |
| Configuration Manager | Owns formal configuration snapshots and versions |
| Audit Writer | Records controlled changes and decisions |
| Release Readiness | Consumes accepted requirements and verification evidence; retains release authority |

## 14. Security and governance boundaries

- Default deny applies to controlled operations.
- Model output, retrieved documents, web content and generated trace links are untrusted inputs.
- Models may propose requirements, mappings, test ideas and impact reports; they cannot approve them.
- GPT's central recommendation role is not user approval authority.
- No traceability relationship grants IAM permission, Governance approval, execution permit or budget.
- A checkpoint, backup, event or restored snapshot cannot revive expired/revoked approvals or permits.
- Traceability changes affecting approved baselines require the applicable change-control process.
- Critical/High security requirements cannot be waived by a high aggregate coverage score.
- Evidence must bind to immutable versions where possible.
- Secrets and restricted payloads must not be copied into requirement descriptions or traceability metadata.
- Audit failure and policy uncertainty follow the canonical policy and applicable risk-tier behavior.

## 15. Test strategy

The scenarios below are local design references only. They are not globally reserved Test IDs. Formal IDs must be assigned after repository-wide identifier inventory and Quality Management reservation.

| Scenario | Expected result |
|---|---|
| Duplicate requirement ID | Reject |
| Missing source on a requirement proposed for approval | Block approval or mark unresolved according to lifecycle policy |
| Critical requirement without owner | Quality gate blocked |
| Invalid ADR/API/TEST reference | Link rejected or marked unresolved; never silently accepted |
| Superseded target reference | Mark stale and preserve history |
| PASS without authoritative test evidence | Reject PASS claim |
| Implementation reference without immutable commit/version | Mark implementation traceability incomplete |
| Policy change without impact analysis | Block affected acceptance/release evaluation |
| Mutation of approved historical requirement | Preserve prior version and require governed change |
| N/A without rationale | Reject N/A classification |
| Concurrent link updates | No lost update or inconsistent graph |
| Cyclic dependency | Detect and report; reject where cycle is prohibited |
| Restart/recovery | Requirement and link history remains consistent |
| Model-generated approval claim | Treat as untrusted; no approval state change |
| Incomplete impact analysis | Do not mark analysis complete |
| Coverage score conflicts with mandatory security gate | Mandatory gate prevails |

Testing must distinguish static integrity checks, unit tests, contract tests, integration tests, security tests, recovery tests and acceptance tests. Documentation review is not implementation verification.

## 16. Reporting and dashboards

Proposed views:

- Requirements Overview — count by category, priority and lifecycle.
- Traceability Coverage — coverage by domain, module, priority and release.
- Orphan & Gap Monitor — missing owners, missing controls, missing tests and stale links.
- Change Impact Center — affected records and recommended regression scope.
- Acceptance Evidence View — acceptance criteria, test runs and evidence references.
- Release Traceability View — requirement-to-commit-to-quality-gate chain.
- Baseline Comparison — changes between two immutable baselines.

Reports must show calculation time, baseline commit, registry versions, excluded/N/A records and unresolved links. Do not present a single score without its denominator and gap breakdown.

## 17. Acceptance criteria for the architecture

This architecture is ready for formal design acceptance when:

1. Each object class has exactly one authoritative owner.
2. All relationship types and direction rules are documented.
3. Requirement lifecycle is separate from approval, implementation, verification and release states.
4. Existing identifiers are reused; no collision or silent renumbering is introduced.
5. Historical versions and link changes are preserved.
6. Coverage logic distinguishes missing, stale, invalid and justified N/A links.
7. Impact analysis covers direct and transitive dependencies.
8. Evidence links bind to exact versions or immutable revisions where possible.
9. API and data proposals are reviewed by their owning registries.
10. Security boundaries prevent models or traceability links from granting authority.
11. Test scenarios are registered by Quality Management after global ID reconciliation.
12. Independent architecture/security review is recorded separately from implementation tests.

## 18. Known gaps and deferred decisions

- The complete global identifier inventory is not yet established.
- Existing API and test identifier overlaps require reconciliation by the Global ID Registry.
- The canonical module registry and all module specifications need a consolidated inventory.
- Some registries are currently design drafts rather than implemented services.
- Exact schema constraints and migrations require Database Manager design and review.
- API paths and contracts require Contract Registry approval.
- Requirement approval workflow and authorization scopes must use Governance, not a parallel RTS approval engine.
- Coverage weights and thresholds are provisional and require empirical validation.
- Change-impact traversal limits, cycle handling and large-graph performance need design validation.
- Requirements for exploratory work, platform enablers and technical debt need clear classification.
- No implementation, schema migration, API endpoint, test execution or release action is performed by this document.

## 19. Status summary

| Area | Status |
|---|---|
| Architecture concept | DRAFT |
| Ownership boundaries | PROPOSED |
| Relationship model | PROPOSED |
| Requirement lifecycle | PROPOSED |
| Data model | PROPOSED |
| API surface | PROPOSED |
| Security model | DESIGN ONLY |
| Test scenarios | NOT REGISTERED |
| Implementation | NOT IMPLEMENTED |
| Tests | NOT EXECUTED |
| Independent review | NOT COMPLETED |
| Production readiness | NO-GO |
