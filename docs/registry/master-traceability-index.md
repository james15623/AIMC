# AIMC Master Traceability Index v1.3

> Status: DRAFT — CURRENT BRANCH SNAPSHOT / TRACEABILITY RECONCILIATION  
> Index revision: v1.3  
> Repository: `james15623/AIMC`  
> Branch: `docs/aimc-v1.2.2-role-sync`  
> Inventory baseline commit: `58cab63b57d9734fe39c7d332a06590c28848c00`  
> Scope: All 29 tracked repository files inspected at the pinned feature-branch HEAD; see §14, §17–§24 for current reconciliation and limitations  
> Validator implementation: COMMITTED IN FEATURE BRANCH / NOT EXECUTED; Runtime integration: NOT IMPLEMENTED  
> Tests: WRITTEN / NOT EXECUTED  
> Independent review: NOT COMPLETED  
> Release disposition: NO-GO for paid dispatch, Runner, Release Apply, merge and production

## 1. Purpose

This document is the navigation and traceability entry point for AIMC's repository specifications, registries and configuration baselines.

It answers:

- Which project documents actually exist in the indexed repository baseline?
- Which document is authoritative for each information domain?
- Which files are indexes, specifications, policies, configuration examples or verification plans?
- Which design artifacts are committed, and which remain proposals outside the repository?
- Where are the known gaps, conflicts and stale-reference risks?
- What must be checked before implementation or release decisions?

This index is a directory and cross-reference map. It is not a replacement for any owning specification, policy, registry, test result or approval record.

**Presence in Git is not evidence of approval, implementation, successful testing, security validation or production readiness.**

## 2. Baseline and inventory method

The inventory was rechecked against the repository root, `docs/`, `docs/registry/` and `config/` at the pinned feature-branch HEAD:

`4f0b3bc288373a02ec8235453b9ef3bb72a0c083`

The verified repository structure at the pinned input snapshot is:

```text
AIMC/
├── README.md
├── config/
│   ├── budgets.yaml
│   ├── env.example
│   ├── models.yaml
│   └── policy.yaml
└── docs/
    ├── architecture.md
    ├── security-and-release.md
    ├── test-matrix.md
    └── registry/
        ├── adr-registry.md
        ├── end-to-end-security-verification-plan.md
        ├── global-id-legacy-mapping-registry.md
        ├── master-specification-registry.md
        ├── master-traceability-index.md
        ├── requirements-traceability-architecture.md
        ├── security-control-traceability-matrix.md
        ├── specification-conflict-audit.md
        ├── specification-consistency-audit-v1.0.md
        └── version-supersession-map.md
```

This is the verified inventory for the inspected directories, not a claim that every possible Git object, historical branch, external design note or untracked local file has been inventoried.

## 3. Authority principles

1. `config/policy.yaml` remains the canonical security and dispatch policy authority.
2. `config/budgets.yaml` remains the canonical budget configuration source.
3. `config/models.yaml` remains the provider/model configuration source, subject to its own approved role and provider rules.
4. `docs/architecture.md` defines the v1.2.3 workflow-completion-integrity design revision; it does not prove implementation.
5. `docs/security-and-release.md` defines security and release requirements; it does not prove controls are implemented.
6. `docs/test-matrix.md` defines test and acceptance expectations; it does not prove tests ran or passed.
7. Registry documents index, map or analyze records; they do not silently become a second authority for the source domains.
8. Git commit history records repository changes; a commit does not mean the content has passed technical, security or release approval.
9. Model outputs, external sources and generated mappings are untrusted proposals until verified and accepted through the relevant process.
10. No index entry grants permission to activate providers, spend money, execute Runner, change policy, merge or release.

If two documents conflict, use the owning authority and approved change-control process. Do not resolve a conflict merely by choosing the newest filename or the document with the broadest scope.

## 4. Repository document inventory

### 4.1 Project entry point

| Path | Type | Responsibility | Observed status |
|---|---|---|---|
| `README.md` | Repository entry point | Project title only | Minimal placeholder; no architecture or implementation claim |

### 4.2 Core specifications

| Path | Authority / responsibility | Observed document status | Important limitation |
|---|---|---|---|
| `docs/architecture.md` | AIMC architecture requirements and core system behavior | v1.2.3 DESIGN REVISION / NOT IMPLEMENTED / TESTS NOT EXECUTED / NO-GO | Design revision is not implementation evidence |
| `docs/security-and-release.md` | Security requirements, paid/free dispatch boundaries, release controls | DESIGN REVISION APPROVED / NOT IMPLEMENTED / TESTS NOT EXECUTED / NO-GO | Controls have not been proven in runtime |
| `docs/test-matrix.md` | Test requirements, environments, acceptance gates and evidence rules | TESTS NOT EXECUTED / NO-GO | Existing test IDs require global inventory and reconciliation |

### 4.3 Registry and traceability documents

| Path | Primary responsibility | Observed status / limitation |
|---|---|---|
| `docs/registry/master-specification-registry.md` | Master module inventory, ownership, model-role baseline, status dimensions and intended registry map | DRAFT; some target registry paths listed there are not present in this baseline |
| `docs/registry/adr-registry.md` | ADR lifecycle, decision status and architecture decision index | DRAFT; ADR acceptance must be assessed per record |
| `docs/registry/specification-conflict-audit.md` | Known and plausible specification conflicts | PRELIMINARY; repository-wide verification not completed |
| `docs/registry/global-id-legacy-mapping-registry.md` | Identifier namespaces, legacy mapping and collision policy | v0.4 semantic classification and draft validation contract recorded; global uniqueness not established |
| `docs/registry/security-control-traceability-matrix.md` | Security controls mapped to owners, enforcement boundaries and test references | DRAFT; not implemented, tested or independently reviewed |
| `docs/registry/end-to-end-security-verification-plan.md` | End-to-end negative, integration, recovery and controlled-operation test scenarios | DRAFT; scenarios are local plan references, not formally reserved Test IDs; tests NOT RUN |
| `docs/registry/requirements-traceability-architecture.md` | Requirement records, typed links, coverage, gap analysis and change-impact design | DRAFT; data/API proposals not approved or implemented |
| `docs/registry/specification-consistency-audit-v1.0.md` | Cross-document consistency findings AUD-001–AUD-007 and remediation status | DRAFT; documentation review only; findings remain open or partially resolved; no runtime verification |
| `docs/registry/version-supersession-map.md` | Version and change-impact map for the v1.2.1 baseline and later scoped decisions | DRAFT; no project-wide supersession approval; original ADR mapping and requirement-level coverage remain incomplete |
| `docs/registry/identifier-validation-specification.md` | Deterministic identifier validation contract, ownership, references, ranges, aliases and fixtures | v0.1 DRAFT; depends on explicit namespace governance approval; validator NOT IMPLEMENTED; fixtures NOT EXECUTED |
| `docs/registry/namespace-governance-decision.md` | Proposed namespace ownership, canonical forms, legacy compatibility, lifecycle and approval decisions NG-01–NG-10 | v0.1 DRAFT; all decisions PENDING; no namespace policy approved or migration authorized |

### 4.4 Configuration baselines

| Path | Authority / responsibility | Observed status | Important limitation |
|---|---|---|---|
| `config/policy.yaml` | Canonical security, authorization and dispatch policy | v1.2.1 DESIGN REVISION APPROVED / NOT IMPLEMENTED / TESTS NOT EXECUTED / NO-GO | Policy text is not proof of enforcement |
| `config/budgets.yaml` | Budget caps, currency, reservations and cost-control requirements | v1.2.1 DESIGN REVISION APPROVED / NOT IMPLEMENTED / TESTS NOT EXECUTED / NO-GO | Null/unconfigured caps must not be interpreted as unlimited permission |
| `config/models.yaml` | Provider slots, model configuration, roles and provider execution prerequisites | v1.2.2 MODEL ROLE SYNCHRONIZATION DESIGN APPROVED / NOT IMPLEMENTED / TESTS NOT EXECUTED / NO-GO | Config schema compatibility NOT VERIFIED; providers remain disabled/not activated |
| `config/env.example` | Safe example of environment variables and local execution settings | v1.2.1 design example; NOT IMPLEMENTED / TESTS NOT EXECUTED | Example file is not a secret store; real credentials must not be committed |

## 5. Registry authority map

| Domain | Canonical authority | Indexing / supporting documents |
|---|---|---|
| Overall specification and module inventory | Master Specification Registry | This index |
| Architecture requirements | `docs/architecture.md` | ADR Registry, Conflict Audit, Requirements Traceability Architecture |
| Architecture decisions | ADR Registry, subject to recorded decision status and approval basis | Master Specification Registry, this index |
| Security policy and dispatch decisions | `config/policy.yaml` | Security and Release Specification, Security Control Traceability Matrix |
| Budget configuration | `config/budgets.yaml` | Architecture and Security/Release specifications |
| Provider/model configuration | `config/models.yaml` | Architecture specification, Master Specification Registry |
| Security/release requirements | `docs/security-and-release.md`, with policy authority retained by `config/policy.yaml` | Security Control Traceability Matrix, End-to-End Security Verification Plan |
| Test definitions and acceptance requirements | `docs/test-matrix.md` until a formal Test Registry is established | End-to-End Security Verification Plan, Quality Management design |
| Legacy/global identifiers | Global ID & Legacy Mapping Registry, pending full inventory | All registries; canonical object owners retain object semantics |
| Requirements and cross-document links | Requirements Traceability Architecture is design-only; no operational registry is implemented | Master Traceability Index, Master Specification Registry |
| Conflict tracking | Specification Conflict Audit | Owning source documents |
| Implementation evidence | Git repository commit, path and immutable artifact evidence | Future Implementation Registry proposal; not present in this baseline |
| Formal release decision | Governance and release process defined by approved security/release requirements | Future release registry may index evidence but cannot grant approval |

A supporting document may describe a domain without owning it. The table above must not be interpreted as transferring ownership.

## 6. End-to-end traceability navigation

The target chain is:

`REQ → ADR → MOD → API/CTR → DATA → SEC → TEST → EVID → IMPL → REL`

Use the following navigation rules:

1. Start with the requirement source and its acceptance criteria.
2. Follow the ADR reference to the approved decision and its conditions.
3. Follow the module reference to the single authoritative owner.
4. Follow API/Contract and Data references only when applicable.
5. Follow security controls to the canonical policy and enforcement owner.
6. Follow test references to the test definition and actual execution record.
7. Follow evidence to immutable run, environment and artifact references.
8. Follow implementation to repository path and exact commit or artifact hash.
9. Follow release to the authorized quality-gate and Governance decision.

A missing link must be reported as a traceability gap. Do not fill it with an assumed ID or a conversational draft.

## 7. Documents and registries not yet present in this repository baseline

The current Master Specification Registry lists or anticipates several registry targets that were not found in the verified `docs/registry/` directory at baseline commit `4f0b3bc288373a02ec8235453b9ef3bb72a0c083`.

| Proposed document / capability | Repository state at baseline | Required next action |
|---|---|---|
| API Registry | Not present at listed target path | Reconcile legacy API identifiers; define owner and complete contracts before committing |
| Data Model Registry | Not present at listed target path | Consolidate data-domain ownership and validate schema proposals |
| Interface / Contract Registry | Not present at listed target path | Establish contract authority and compatibility lifecycle |
| Security Control Registry | Not present as a separate registry | Decide whether the existing Security Control Traceability Matrix is sufficient or a distinct registry is justified |
| Test Registry | Not present as a separate registry | Reconcile existing test IDs and establish Quality Management ownership |
| Implementation Registry | Not present | Define immutable commit/artifact evidence model |
| Module Registry | No separate registry file found | Determine whether Master Specification Registry remains sufficient or a dedicated registry is needed |

These are not assertions that the concepts have never been designed. Some have been discussed as design drafts. They are marked absent only as committed files at the inspected branch baseline.

## 8. Design material not yet committed as repository specifications

The following architecture topics have been developed as design material in project discussions, but must not be treated as committed, reviewed, implemented or tested specifications unless a corresponding file is independently verified in Git:

- Workflow Engine.
- Persistent Memory & Knowledge Base.
- Governance Engine.
- Observability & Performance Intelligence.
- Foundation Architecture and Interface Contracts.
- Data Model and Security Boundaries.
- Foundation Test Plan.
- Long-Term Architecture Roadmap.
- Integration Architecture.
- API Gateway & API Architecture.
- Scheduler & Notification Architecture.
- Runner & Workspace Security Architecture.
- Provider & Model Orchestration.
- Autonomous Research & Business Discovery.
- Self-Optimization & Adaptive Intelligence.
- External AI Ecosystem Intelligence.
- System Architecture Integration and Consistency Reviews.
- Identity & Access Management.
- Tool Registry & Permission Architecture.
- Configuration Management.
- Disaster Recovery & Backup.
- Interface & Contract Registry.
- Central Emergency Control.
- Database & Migration Management.
- Integrated Test & Quality Management.
- Data Model Registry and API Registry drafts.

This list is a navigation warning, not a complete specification inventory. Each item requires a separate source-of-truth decision, review, ownership assignment and repository action before it can be called a formal project document.

## 9. Known cross-document risks and unresolved issues

1. **Identifier collisions and aliases:** existing API and test identifiers are not globally reconciled. No collision-free claim is permitted.
2. **Stale target paths:** Master Specification Registry includes planned registry paths that do not all exist in the current tree.
3. **Model-role/configuration alignment:** role decisions and older configuration/document wording require a controlled consistency review; this index does not silently edit role assignments.
4. **Policy vs supporting security documents:** `config/policy.yaml` remains canonical; supporting matrices and plans cannot override it.
5. **Test IDs vs scenario labels:** E2E-Sxx labels are plan-local references, not formal Test Registry IDs.
6. **Requirements traceability maturity:** the architecture exists as a draft, but no operational Requirements Registry, graph or impact analyzer is implemented.
7. **Implementation evidence:** this repository baseline contains documentation/configuration inventory; this index does not assert runtime code, CI pass, local test execution or production deployment.
8. **Independent review:** document existence and commit success do not equal independent technical or security acceptance.
9. **Version semantics:** schema, document, configuration, policy, contract, component and baseline versions must remain distinct.
10. **Release status:** paid dispatch, Runner, Release Apply, merge and production remain NO-GO under the current documented baseline.

The Specification Conflict Audit remains the detailed issue register. This index summarizes navigation risks and does not close findings.

## 10. Change-control requirements for this index

Whenever a file is added, renamed, moved, superseded or materially changed:

1. Re-read the repository tree at the target branch and exact commit.
2. Confirm the file path, content, version and current status.
3. Update this index with the authoritative owner and cross-references.
4. Preserve old paths as superseded aliases where historical traceability requires them.
5. Recheck links, identifier references and status wording.
6. Record the baseline commit used for the inventory.
7. Submit material authority or scope changes to the owning review process.
8. Do not infer implementation or test status from a document change.
9. Do not change policy, budget, provider activation, Runner, GitHub permissions or release state through an index update.
10. Require explicit approval for separately controlled repository mutations and release operations.

This index should be updated in the same governed change set as material registry reorganization where practical, but its update must never substitute for review of the underlying content.

## 11. Readiness snapshot

| Area | Current repository-level assessment |
|---|---|
| Core architecture specification | Present; v1.2.3 design revision, implementation not established |
| Security and release specification | Present; implementation not established |
| Test matrix | Present; tests not executed |
| Master/ADR registries | Present as drafts |
| Specification conflict audit | Present; preliminary only |
| Global ID registry | Present; v0.4 semantic classification and draft validation specification recorded; global uniqueness not established |
| Version supersession map | Present as v0.1 draft; no project-wide supersession approval |
| Security traceability | Present as draft |
| End-to-end security test plan | Present as draft; scenarios not executed |
| Requirements traceability architecture | Present as draft; not implemented |
| API/Data/Contract/Test/Implementation registries | Not present as separate committed files at listed target paths |
| Runtime implementation | Not established by this index |
| Independent security acceptance | Not completed |
| Production readiness | NO-GO |

## 12. Acceptance criteria for the Master Traceability Index

The index is ready for formal review when:

1. All paths listed as present resolve at the pinned baseline commit.
2. Every indexed document has a clear type, owner and status.
3. Canonical policy/configuration authorities are not duplicated.
4. Drafts, approved designs, implementations and executed tests are clearly distinguished.
5. Absent registry targets and chat-only design material are explicitly separated from committed files.
6. Legacy identifiers and unresolved collisions are not silently normalized.
7. Cross-document conflicts remain visible until closed by the owning process.
8. Every implementation or release claim is backed by immutable evidence.
9. The index can be regenerated or checked against the repository tree without relying on conversational memory.
10. Independent review and implementation tests are recorded separately.

## 13. Status

- Index content: DRAFT
- Repository inventory: VERIFIED for all 20 tracked files at pinned HEAD `b2fdf7a4e969d727288db4282e03e2c3d6a596bd`
- Full historical branch inventory: NOT COMPLETED
- Global identifier uniqueness: NOT ESTABLISHED
- Cross-document consistency: NOT COMPLETED
- Independent review: NOT COMPLETED
- Runtime implementation: NOT VERIFIED
- Tests: NOT EXECUTED
- Production readiness: NO-GO


## 14. Current branch reconciliation (AUD-003 follow-up)

### 14.1 Pinned snapshot and self-inclusion

This reconciliation was refreshed against feature-branch HEAD:

`b2fdf7a4e969d727288db4282e03e2c3d6a596bd`

The inventory contains 20 tracked files: `README.md`, four files under `config/`, three files directly under `docs/`, and twelve files under `docs/registry/`. This index, the Specification Consistency Audit, the Version Supersession Map, the Identifier Validation Specification and the Namespace Governance Decision Proposal are included in that count.

The pinned commit above is the input snapshot used for this v0.7 revision. The commit that records this v0.7 index update is a subsequent repository state and must not be confused with the immutable input snapshot. On every later material repository change, the index must be refreshed against the new exact HEAD.

### 14.2 Current document and configuration version ledger

The following versions and statuses were read from the files at the pinned snapshot. A version number is local to its document or configuration schema; it is not a single project-wide release version.

| Path | Observed version | Current recorded status | Evidence boundary |
|---|---|---|---|
| `docs/architecture.md` | 1.2.3 | Workflow completion integrity design revision; NOT IMPLEMENTED; TESTS NOT EXECUTED; NO-GO | Design requirements only |
| `docs/security-and-release.md` | 1.2.1 | Design revision approved; NOT IMPLEMENTED; TESTS NOT EXECUTED; NO-GO | Security/release requirements only |
| `docs/test-matrix.md` | 1.2.3 | Tests NOT EXECUTED; NO-GO | Test definitions and scenarios, not execution evidence |
| `config/models.yaml` | 1.2.2 | Model role synchronization design approved; config schema compatibility NOT VERIFIED; NOT IMPLEMENTED; TESTS NOT EXECUTED | Providers remain disabled / not activated |
| `config/policy.yaml` | 1.2.1 | Design revision approved; NOT IMPLEMENTED; TESTS NOT EXECUTED | Policy text is not runtime enforcement evidence |
| `config/budgets.yaml` | 1.2.1 | Design revision approved; NOT IMPLEMENTED; TESTS NOT EXECUTED | Budget controls are not runtime enforcement evidence |
| `config/env.example` | 1.2.1 | Design example; NOT IMPLEMENTED; TESTS NOT EXECUTED | Example environment template only |
| `docs/registry/master-specification-registry.md` | v0.1 | DRAFT; implementation NOT IMPLEMENTED; tests NOT EXECUTED; review not independent | Registry status does not approve every listed specification |
| `docs/registry/adr-registry.md` | v0.3 | DRAFT; record recovery and status reconciliation remain | ADR ranges and individual decision authority require record-level evidence |
| `docs/registry/global-id-legacy-mapping-registry.md` | v0.4 | DRAFT; semantic classification and draft validation contract recorded; global uniqueness NOT ESTABLISHED; validator/tests NOT IMPLEMENTED/NOT EXECUTED | Classification/specification are not a uniqueness proof |
| `docs/registry/security-control-traceability-matrix.md` | v0.1 | DRAFT; NOT IMPLEMENTED / NOT VERIFIED; tests NOT EXECUTED; independent security review NOT COMPLETED | Matrix is a mapping/design artifact |
| `docs/registry/end-to-end-security-verification-plan.md` | v0.1 | DRAFT; implementation NOT VERIFIED; independent security review NOT COMPLETED | Scenarios are a plan, not executed tests |
| `docs/registry/requirements-traceability-architecture.md` | v0.1 | DRAFT; NOT IMPLEMENTED; tests NOT EXECUTED; independent review NOT COMPLETED | Proposed traceability architecture, not an operational registry |
| `docs/registry/specification-conflict-audit.md` | v0.1 | PRELIMINARY DESIGN AUDIT; implementation/tests NOT EXECUTED; independent review NOT COMPLETED | Preliminary issue register, not closure evidence |
| `docs/registry/specification-consistency-audit-v1.0.md` | v1.0 | DRAFT repository-backed document review; code execution/local tests NOT PERFORMED; implementation NOT VERIFIED | AUD-001/002/006 partially resolved; other findings remain open |
| `docs/registry/master-traceability-index.md` | v0.6 at input snapshot | DRAFT; this repository snapshot and version ledger are navigation metadata only | This v0.7 revision updates the index; does not certify global traceability |
| `docs/registry/version-supersession-map.md` | v0.1 | DRAFT; scoped change relationships recorded; complete supersession coverage and formal approval NOT ESTABLISHED | Does not itself amend or supersede normative requirements |

### 14.3 Authority and version interpretation

1. `config/policy.yaml` remains the canonical security, authorization and dispatch policy authority. Supporting matrices, architecture text and audit documents cannot override it.
2. `config/budgets.yaml` remains the canonical budget configuration source.
3. `config/models.yaml` remains the provider/model configuration source. Its 1.2.2 role synchronization update does not imply provider activation or runtime compatibility.
4. `docs/architecture.md` is at 1.2.3 while `docs/security-and-release.md`, `config/policy.yaml`, `config/budgets.yaml` and `config/env.example` remain at 1.2.1. These version differences are recorded facts, not an assertion that all files form one synchronized release.
5. `docs/test-matrix.md` is at 1.2.3 and contains test definitions, including workflow completion scenarios; no execution result is established by that file's presence.
6. Each registry's own baseline commit records the source snapshot used when it was drafted or updated. Those historical baseline SHAs must not be silently rewritten to the latest HEAD. The current index snapshot and each source document's historical authoring baseline are separate metadata.
7. The Specification Consistency Audit is the current cross-document finding register. Its finding status is distinct from implementation, test, approval and release status.

### 14.4 Audit reconciliation

| Finding | Latest recorded disposition | Remaining evidence required |
|---|---|---|
| AUD-001 — model-role configuration drift | PARTIALLY_RESOLVED | Runtime schema compatibility and proof that runtime consumers use the canonical role mapping |
| AUD-002 — workflow completion integrity | PARTIALLY_RESOLVED | Runtime completion enforcement, persistence/event ordering tests and independent review |
| AUD-003 — stale/self-excluding Master Traceability Index | DOCUMENTATION UPDATE RECORDED IN THIS REVISION; NOT INDEPENDENTLY ACCEPTED | Recheck after commit; independent review and future automated tree/index consistency check |
| AUD-004 — global identifier uniqueness | PARTIALLY_RESOLVED — semantic classification, validation contract and namespace governance proposal documented; all NG-01–NG-10 remain PENDING | Explicitly approve/amend governance decisions, publish policy manifest, recover source records, implement validator, execute tests and independent review |
| AUD-005 — approved v1.2.1 baseline and later decisions lack supersession map | PARTIALLY_RESOLVED — draft map recorded | Original ADR sources were not recovered from available refs; keep CDR-001–008 unmapped, decide whether to ratify selected CDRs as new records, complete requirement-level diff, obtain required independent review and explicit approval of normative supersession |
| AUD-006 — task required-role semantics | PARTIALLY_RESOLVED | Runtime consumer verification and tests proving legacy provider flags cannot weaken task requirements |
| AUD-007 — security and verification plans are not execution evidence | OPEN | Actual controlled test execution, immutable evidence and independent security review |

The index update itself does not close any runtime, security, identifier, approval or release finding.

### 14.5 Current readiness boundary

- Repository file inventory: VERIFIED for the 20 tracked files at the pinned input snapshot.
- Index self-inclusion: RECORDED.
- Version Supersession Map: RECORDED as DRAFT; no project-wide supersession approval.
- Current document/configuration version ledger: RECORDED from file headers at the pinned input snapshot.
- Cross-document semantic consistency: NOT ESTABLISHED.
- Global identifier uniqueness: NOT ESTABLISHED.
- Runtime implementation: NOT VERIFIED.
- Local or CI test execution: NOT ESTABLISHED by this review.
- Independent technical/security review: NOT COMPLETED.
- Provider activation, paid dispatch, Runner, Release Apply, merge and production: NO-GO.

This section supersedes earlier inventory counts, stale-version descriptions and self-exclusion statements in this index wherever they conflict. It does not rewrite the historical baselines inside the individual source documents.


## 15. ADR source-recovery snapshot

Pinned input snapshot for this index revision: `4f0b3bc288373a02ec8235453b9ef3bb72a0c083`.

- ADR registry is now v0.3 and contains a bounded source-recovery audit.
- The current feature branch has 18 tracked files; no standalone individual ADR source files or individual ADR record headings were found.
- Earlier available refs (v1.1 baseline, v1.2 design revision and main) contain no separate ADR source files; their architecture, security/release and test-matrix documents contain no ADR/CDR identifiers.
- CDR-001–008 remain distinct and UNMAPPED. No historical ADR number has been inferred or allocated.
- ADR-181 is an unresolved identifier inventory discrepancy: the global ID inventory mentions it, while the ADR registry range table ends at ADR-180 and no individual ADR-181 record was recovered.
- AUD-005 remains PARTIALLY_RESOLVED, not closed. This repository evidence review does not establish original approval evidence, project-wide supersession approval, implementation, tests or release readiness.

The pinned snapshot is an immutable input reference for this index revision. The commit that records this index update is a later repository state.


## 16. AUD-004 semantic identifier snapshot

Pinned input snapshot for this index revision: `4f0b3bc288373a02ec8235453b9ef3bb72a0c083`.

- Global ID & Legacy Mapping Registry was v0.3 at the historical semantic-audit snapshot and contains the semantic classification appendix based on all 18 files then present.
- The expanded lexical scan recognized 318 distinct identifier-shaped tokens. This includes references, ranges and examples and must not be represented as a count of canonical records.
- The semantic appendix distinguishes 208 Test Matrix rows, 21 security controls, 26 E2E plan-local scenarios and 15 WF-COMP local scenarios.
- API-001–014 and REL-001–020 remain legacy test IDs with unresolved type-collision risks against proposed API endpoint and release-record namespaces.
- CDR-001–008 repeated appearances in the ADR Registry are a primary register plus a reconciliation summary, not duplicate allocations.
- AUD/SCA ownership, ADR range placeholders, ADR-181 discrepancy and source-recovery references remain unresolved.
- No IDs were migrated, renamed, retired or allocated. No validator or tests were implemented/executed.
- AUD-004 is PARTIALLY_RESOLVED at the documentation level only; global uniqueness is NOT ESTABLISHED and release posture remains NO-GO.


## 17. AUD-004 identifier validation specification snapshot

Pinned input snapshot for this index revision: `b5fb0792092618bfec7b29c2d4a87b337c867fc8`.

- The recursive Git tree was complete (`truncated: false`) and contained 19 tracked files at this snapshot: README (1), config (4), docs direct (3), docs/registry (11).
- `docs/registry/identifier-validation-specification.md` v0.1 was added in commit `e786665f391f885c52bf245c1db1949297e5bea1`.
- `docs/registry/global-id-legacy-mapping-registry.md` was updated to v0.4 in commit `1b1d1f28c826b09fddb9ab4b886a689747622c4d`.
- `docs/registry/specification-consistency-audit-v1.0.md` records the AUD-004 validation-specification follow-up in commit `b5fb0792092618bfec7b29c2d4a87b337c867fc8`.
- The validation specification is DRAFT and non-normative. Namespace policy and ownership are not approved; it does not allocate, reserve or migrate identifiers.
- The specification defines canonical record metadata, typed syntax proposals, occurrence classification, duplicate/owner checks, reference resolution, range validation, API/REL collision handling, AUD/SCA ownership, plan-local E2E/WF semantics, alias migration states and deterministic PASS / FAIL / BLOCKED / NOT_RUN outcomes.
- Six positive and fifteen negative fixture expectations are specified, but none are executable test evidence; all remain NOT RUN.
- Existing IDs remain unchanged. Validator NOT IMPLEMENTED; global uniqueness NOT ESTABLISHED; independent review NOT COMPLETED.
- AUD-004 remains PARTIALLY_RESOLVED at documentation/reconciliation level only. Release posture remains NO-GO.


## 18. AUD-004 namespace governance decision snapshot

Pinned input snapshot for this v0.7 index revision: `b2fdf7a4e969d727288db4282e03e2c3d6a596bd`.

- The recursive Git tree was complete (`truncated: false`) and contained 20 tracked files: README (1), config (4), docs direct (3), docs/registry (12).
- `docs/registry/namespace-governance-decision.md` v0.1 was added in commit `89189d99fc26db9cb744a0a8b10e1fa835f5ca62`.
- `docs/registry/identifier-validation-specification.md` was updated to depend explicitly on namespace governance approval in commit `56a7403b883a7bda98f78d2de84821a791c5bfc7`.
- `docs/registry/global-id-legacy-mapping-registry.md` was updated to v0.5 and clarified that prior namespace/alias examples are draft only in commit `b9fb1c5a04570a5a40f715c37dbe53b039b20638`.
- `docs/registry/specification-consistency-audit-v1.0.md` records this follow-up in commit `b2fdf7a4e969d727288db4282e03e2c3d6a596bd`.
- The proposal recommends domain-qualified API and TEST identifiers, preserving legacy API/REL test IDs, considering RLS-NNN for future release records, keeping AUD/SCA separate, E2E/WF plan-local and CDR distinct from ADR pending evidence.
- All decision items NG-01–NG-10 remain PENDING. The proposal does not approve a namespace policy, create an active policy manifest, allocate identifiers or authorize migration.
- Existing identifiers remain unchanged. Validator NOT IMPLEMENTED; tests NOT EXECUTED; global uniqueness NOT ESTABLISHED; independent review NOT COMPLETED.
- AUD-004 remains PARTIALLY_RESOLVED at documentation/reconciliation level only; release posture remains NO-GO.


## 19. AUD-004 approved namespace policy and current branch snapshot

Pinned input snapshot for this v0.8 index revision: `a7fce064a40e735d4bd7ea35b0153c831e8d825d`.

The recursive Git tree at the pinned snapshot contains 21 tracked files: README (1), config (4), docs direct (3), docs/registry (13). This v0.8 index update is a subsequent commit and must not be confused with its pinned input snapshot.

### 19.1 Approved governance records

| Path | Revision / status | Commit |
|---|---|---|
| `docs/registry/namespace-policy.yaml` | v1.0.0 — APPROVED normative manifest | `92866873cb78b356779b496a84891a858d1e63c2` |
| `docs/registry/namespace-governance-decision.md` | v1.0 — APPROVED NG-01–NG-10 | `8e625645df32c031aa63cf9fd4c91a4c647e2fc1` |
| `docs/registry/identifier-validation-specification.md` | v0.2 — draft validator design bound to approved namespace policy | `6ae2d900adb1e13be678351ed3c03f62444c9be8` |
| `docs/registry/global-id-legacy-mapping-registry.md` | v0.5 — historical inventory reconciled to approved namespace policy | `f574ab172f9802c1c0d3405d21ba63d88aaf0f2f` |
| `docs/registry/specification-consistency-audit-v1.0.md` | §15 records approved namespace decisions; AUD-004 remains partially resolved | `a7fce064a40e735d4bd7ea35b0153c831e8d825d` |

### 19.2 Approved policy disposition

- NG-01–NG-10: APPROVED AS PROPOSED on 2027-01-01.
- API endpoints: `API-<DOMAIN>-NNN`; legacy API-001–014 remain test IDs.
- Future canonical tests: `TEST-<DOMAIN>-NNN`; existing legacy IDs unchanged pending separate migration approval.
- Future release records: `RLS-NNN`; legacy REL-001–020 remain test IDs.
- AUD/SCA remain separate owner-scoped finding families.
- E2E/WF-COMP remain plan-local; CDR remains distinct from ADR.
- Canonical records have one authoritative owner; canonical ID strings are globally unique; local plan keys are scoped.
- Lifecycle, approval and migration state are separate dimensions.
- No identifier was allocated, reserved, renamed, retired or migrated by the policy approval.

### 19.3 AUD-004 current disposition and evidence boundary

| Item | Current status |
|---|---|
| Namespace policy decisions | APPROVED |
| Versioned policy manifest | PUBLISHED |
| Legacy ID migration | NOT AUTHORIZED / NOT EXECUTED |
| Canonical ID inventory completeness | NOT ESTABLISHED |
| Repository-wide global uniqueness | NOT ESTABLISHED |
| Validator implementation | NOT IMPLEMENTED |
| Positive/negative fixture execution | NOT EXECUTED |
| Independent review | NOT COMPLETED |
| Runtime enforcement | NOT IMPLEMENTED / NOT VERIFIED |

AUD-004 remains PARTIALLY_RESOLVED. The governance approval closes the policy-decision gate only. The validator, full-tree semantic inventory, source-record recovery, execution evidence and independent review remain outstanding. Provider activation, paid dispatch, Runner, PR, merge, release and production remain NO-GO.

This section is the current disposition and supersedes earlier pending-policy statements in historical snapshots (§14 and §18) wherever they conflict. Historical sections remain unchanged as records of their pinned input states.


## 20. AUD-004 first validator implementation snapshot

Pinned input snapshot for this v0.9 index revision: `77df65ae29634c91e46f6b6da30c6cc98cb20177`.

The recursive Git tree at the pinned snapshot is complete (`truncated: false`) and contains 29 tracked files: README (1), config (4), direct docs (3), docs/registry (14), tests (2), tools (3), and root dependency file (1).

### 20.1 New implementation artifacts

| Path | Purpose | Status |
|---|---|---|
| `tools/identifier_validator.py` | Fail-closed structured registry validator | Implemented in feature branch; not executed |
| `tools/identifier_inventory_scanner.py` | Git-tracked text occurrence scanner | Implemented in feature branch; not executed |
| `tools/__init__.py` | Python tools package marker | Added |
| `tests/test_identifier_validator.py` | Validator unit tests | Written; not executed |
| `tests/test_identifier_inventory_scanner.py` | Scanner unit tests | Written; not executed |
| `requirements-validator.txt` | PyYAML dependency declaration | Added |
| `docs/registry/identifier-records.template.yaml` | Structured registry input template | Added; no authoritative registry populated |
| `docs/registry/identifier-validator-implementation.md` | Usage, design boundaries and evidence requirements | Added |

### 20.2 Validation behavior and safety boundary

- The scanner reports identifier-shaped occurrences with source path, line and column; every match is UNCLASSIFIED.
- The validator requires a versioned approved policy, pinned Git HEAD, complete tracked/scanned file counts, a manually reviewed occurrence ledger and a structured record registry.
- Canonical allocations require ACCEPTED lifecycle state and explicit APPROVED evidence, approval reference and scope.
- Legacy test IDs are constrained to the audited ranges and their legacy source.
- Global ID duplicates, owner/type/syntax mismatches, invalid source paths, unresolved references and local-scope collisions are rejected.
- Domain-qualified canonical IDs remain blocked until a policy-owned domain catalogue is approved. The registry cannot self-approve domain tokens.
- Alias resolution remains blocked; E2E/WF plan-local keys cannot be promoted to canonical records by inference.

### 20.3 Historical evidence status at the §20 snapshot

| Item | Status |
|---|---|
| Namespace policy | APPROVED |
| Scanner and validator source | COMMITTED; NOT EXECUTED |
| Unit tests | WRITTEN; NOT EXECUTED |
| Structured authoritative registry | TEMPLATE ONLY; NOT POPULATED |
| Full semantic classification | NOT COMPLETE |
| Global uniqueness | NOT ESTABLISHED |
| CI / runtime integration | NOT IMPLEMENTED |
| Independent review | NOT COMPLETED |
| PR / merge / release | NOT AUTHORIZED |

AUD-004 remains PARTIALLY_RESOLVED. The new source files are not test evidence or proof of repository-wide uniqueness. This section supersedes prior implementation-status summaries for the current snapshot; earlier sections remain historical records.


## 21. AUD-004 validator hardening snapshot

Pinned input snapshot for this v1.0 index revision: `f788e3483edf76dc6675746560e8c8259eee1d3b`.

The 29-file repository tree remains complete (`truncated: false`) at the pinned snapshot. Since the earlier §20 snapshot, the validator has been hardened with occurrence-level classification and provenance checks.

### 21.1 Current implementation

- `tools/identifier_inventory_scanner.py`: Git-tracked text scanner; records each ID-shaped match and location; every match is UNCLASSIFIED.
- `tools/identifier_validator.py`: validates the approved policy and reviewed structured registry; checks global duplicate strings, entity type, namespace syntax, owner, lifecycle, canonical approval evidence, legacy test ranges, source path boundaries, reference resolution, local-key uniqueness, occurrence classification and source-commit binding.
- The occurrence ledger must account for every scanner match exactly once. Definitions, references and plan-local keys must link to their declared records. Examples, ranges, historical mentions and external references require reasons.
- Aliases remain blocked. Domain-qualified IDs require an APPROVED policy-owned domain catalogue; a registry cannot self-authorize domain tokens.
- `tests/test_identifier_validator.py`: 19 test methods by source inspection.
- `tests/test_identifier_inventory_scanner.py`: 4 test methods by source inspection.

### 21.2 Current evidence boundary

| Item | Status |
|---|---|
| Source code | COMMITTED IN FEATURE BRANCH |
| Unit tests | 23 test methods by source inspection; NOT EXECUTED |
| Structured identifier registry | TEMPLATE ONLY; NOT POPULATED |
| Full repository occurrence classification | NOT COMPLETE |
| Global uniqueness | NOT ESTABLISHED |
| CI / runtime integration | NOT IMPLEMENTED |
| Independent review | NOT COMPLETED |
| PR / merge / release | NOT AUTHORIZED |

The 23 figure counts test methods only; it is not a test pass count. No local test command has been executed in this session. No global PASS has been generated. AUD-004 remains PARTIALLY_RESOLVED. This section is the current implementation status; §20 is retained as the prior snapshot.


## 22. AUD-004 current source-review snapshot

Pinned input snapshot for this v1.1 index revision: `37133b5f1a87f0ac066c11dd32523724a22bb38c`.

The complete recursive tree remains at 29 tracked files (`truncated: false`). The validator and scanner source are committed; the test files are present but have not been executed.

### 22.1 Final source-level controls

- Registry source commit is checked against the checked-out Git HEAD.
- The scanner covers the configured text suffixes, including `config/env.example`; unsupported or unreadable tracked files remain skipped and cause tracked/scanned count mismatch, preventing global PASS.
- Every scanner match must appear in the occurrence ledger exactly once and receive an explicit classification.
- Canonical records require ACCEPTED lifecycle and APPROVED allocation evidence, including approval reference and scope.
- Domain tokens are read only from a policy-owned `domain_catalogue` whose status is APPROVED; registry self-approval is rejected.
- Legacy test IDs are constrained to audited ranges, `LEGACY_TEST` type, `Legacy Test Matrix` owner and `docs/test-matrix.md` source.
- Aliases remain blocked; E2E/WF keys remain plan-local.
- Missing Git, malformed inputs, missing registry or incomplete evidence produce BLOCKED rather than a false PASS.

### 22.2 Evidence status

| Item | Status |
|---|---|
| Validator / scanner source | COMMITTED |
| Validator tests | 19 methods by source inspection; NOT EXECUTED |
| Scanner tests | 4 methods by source inspection; NOT EXECUTED |
| Structured authoritative registry | NOT POPULATED |
| Complete semantic inventory | NOT ESTABLISHED |
| Global uniqueness | NOT ESTABLISHED |
| Independent review | NOT COMPLETED |
| CI / runtime integration | NOT IMPLEMENTED |
| PR / merge / release | NOT AUTHORIZED |

The test-method count is not a test result. The source-level review is not independent review. No global PASS has been generated. AUD-004 remains PARTIALLY_RESOLVED; no ID allocation or migration occurred.


## 23. AUD-004 canonical lifecycle refinement snapshot

Pinned input snapshot for this v1.2 index revision: `3fa8d01842ecb7f0cf7a343ae99b40ac18106e68`.

The validator now recognizes approved canonical records across their legitimate lifecycle transitions. ACCEPTED, DEPRECATED, RETIRED and HISTORICAL records are accepted only when original APPROVED allocation evidence, approval reference and scope remain present. DRAFT, PROPOSED and UNRESOLVED entries cannot be treated as allocated canonical IDs.

Current test-method count by source inspection: 20 validator tests and 4 scanner tests (24 total). These tests are WRITTEN / NOT EXECUTED. The structured registry remains a template; complete semantic inventory and global uniqueness are NOT ESTABLISHED. No global PASS, CI/runtime integration, independent review, PR, merge or release has occurred. AUD-004 remains PARTIALLY_RESOLVED.


## 24. AUD-004 exact occurrence coverage snapshot

Pinned input snapshot for this v1.3 index revision: `58cab63b57d9734fe39c7d332a06590c28848c00`.

The recursive Git tree at the pinned snapshot is complete (`truncated: false`) and contains 29 tracked files.

### 24.1 Source-level refinements

- Canonical namespace lookup uses the namespace catalogue key, with entity type validated separately.
- The validator checks each occurrence's source path, line and column against the actual source content.
- The CLI performs a fresh scan at the checked-out HEAD and compares the complete occurrence-key multiset against the reviewed ledger. Missing, extra, duplicated or changed occurrences cannot be hidden by a matching total count.
- The CLI blocks a dirty tracked working tree before scanning, preserving the relationship between checked-out content and the pinned commit.
- Defensive checks reject malformed namespace patterns, approval-state policy and legacy-family policy inputs.

### 24.2 Test and evidence status

| Item | Status |
|---|---|
| Validator test methods | 23 written; NOT EXECUTED |
| Scanner test methods | 4 written; NOT EXECUTED |
| Exact occurrence ledger comparison | Implemented in source; NOT EXECUTED |
| Namespace/entity-type regression | Test written; NOT EXECUTED |
| Clean tracked-tree gate | Implemented in source; NOT EXECUTED |
| Authoritative identifier registry | NOT POPULATED |
| Full semantic classification | NOT COMPLETE |
| Global uniqueness | NOT ESTABLISHED |
| Independent review | NOT COMPLETED |
| CI / runtime integration | NOT IMPLEMENTED |

The test-method count is source inspection only. No local test command or CI run has been performed. No global PASS has been generated. AUD-004 remains PARTIALLY_RESOLVED; no identifier allocation, migration, PR, merge or release occurred.


## 25. AUD-004 scanner completeness enforcement update

Source snapshot: current feature branch `docs/aimc-project-status-2027-01-02`; this section records the later implementation state and does not rewrite the historical snapshots in §§20–24.

### 25.1 Source changes

- Scanner version `0.2.0` now separates intentionally excluded file extensions from tracked paths that fail safe reading.
- Scanner output includes `excluded_file_count`, `excluded_paths`, `scan_errors`, and `coverage_complete`.
- Tracked paths that escape the repository root, are missing/non-regular, or cannot be read as UTF-8 are reported as scan errors rather than silently treated as ordinary exclusions.
- Validator CLI passes the complete scanner evidence object into `validate()`.
- Validator requires fresh scanner evidence; registry-only calls are BLOCKED.
- Registry tracked/scanned counts are compared with actual scanner counts. Scanner coverage must reconcile as tracked = scanned + explicitly excluded, and any scan error blocks validation.
- The previous unconditional tracked = scanned registry-only check has been replaced by scanner-bound count validation, because intentional non-text exclusions are recorded separately.

### 25.2 Added negative-test coverage

| Test module | Current methods by source inspection |
|---|---:|
| `tests/test_identifier_validator.py` | 26 |
| `tests/test_identifier_inventory_scanner.py` | 5 |
| **Total** | **31** |

New cases cover missing scanner evidence, tracked text read errors, registry/scanner count mismatch, and explicit exclusion versus read-error accounting.

### 25.3 Evidence boundary

| Item | Status |
|---|---|
| Scanner/validator source changes | COMMITTED TO FEATURE BRANCH |
| Negative tests | WRITTEN; NOT EXECUTED |
| Python syntax / unit test execution | NOT VERIFIED |
| YAML validation | NOT EXECUTED |
| Structured authoritative registry | TEMPLATE ONLY; NOT POPULATED |
| Global uniqueness | NOT ESTABLISHED |
| Independent review | NOT COMPLETED |
| CI / runtime integration | NOT IMPLEMENTED |
| AUD-004 | PARTIALLY_RESOLVED |

This update is a code change plus source-level test inventory, not test evidence. Do not mark the validator PASS, close AUD-004, enable runtime enforcement, create a PR, merge, or release on the basis of this section.
