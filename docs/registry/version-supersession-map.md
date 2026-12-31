# AIMC Version Supersession and Change-Impact Map v0.1

> Status: DRAFT — DOCUMENTATION RECONCILIATION ONLY  
> Repository: `james15623/AIMC`  
> Branch: `docs/aimc-v1.2.2-role-sync`  
> Source snapshot reviewed: `96e307361716b4dfb82286be399d534c266c8612`  
> Implementation: NOT IMPLEMENTED / NOT VERIFIED  
> Tests: NOT EXECUTED  
> Independent review: NOT COMPLETED  
> Formal project-wide supersession approval: NOT GRANTED BY THIS DOCUMENT  
> Release: NO-GO for paid dispatch, Runner, Release Apply, merge and production

## 1. Purpose

This map records the relationship between the approved v1.2.1 design baseline, later document revisions, configuration revisions and conversation-backed decisions. It prevents commit chronology, file presence, version numbers or draft registry entries from being treated as automatic authority to supersede an approved requirement.

This is a traceability aid. It does not amend policy, approve a new architecture, authorize implementation, activate providers, change budgets, grant permissions or authorize release.

## 2. Interpretation rules

1. The version of a file is local to that file or configuration schema. There is no assumption that every repository file shares one project-wide version.
2. A later commit does not by itself supersede an earlier approved decision.
3. A DRAFT registry, audit, plan or map cannot override an approved owning specification or canonical configuration.
4. A documented user-confirmed decision is recorded with its stated scope. It supersedes earlier text only where the decision explicitly conflicts and the user-confirmed scope covers that subject.
5. A later document revision may amend one requirement while leaving the remainder of the earlier baseline unchanged.
6. A proposal or recommendation is not an accepted decision. Missing approval evidence is recorded as UNVERIFIED / PENDING, not inferred.
7. Supersession is section- or requirement-scoped wherever possible; never assume an entire document is replaced by a partial change.
8. Historical baseline metadata in source files is preserved. This map records current observed versions without rewriting their historical authoring baselines.
9. Canonical authority remains with the owning source: `config/policy.yaml` for security/authorization/dispatch policy; `config/budgets.yaml` for budget configuration; `config/models.yaml` for provider/model configuration; architecture and module specifications for their design domains, subject to required approvals.
10. A reviewer PASS, test PASS, documentation commit or assistant recommendation does not substitute for explicit user approval where required.

## 3. Version and authority ledger

| Artifact | Observed version | Recorded approval/status | Authority and interpretation |
|---|---|---|---|
| `docs/security-and-release.md` | 1.2.1 | DESIGN REVISION APPROVED; NOT IMPLEMENTED; TESTS NOT EXECUTED; NO-GO | Security and release requirements. No later document in this map is recorded as superseding it. |
| `docs/architecture.md` | 1.2.3 | Workflow completion integrity design revision; NOT IMPLEMENTED; TESTS NOT EXECUTED; NO-GO | Architecture requirements. v1.2.3 is a later scoped revision, not evidence that every v1.2.1 artifact was replaced. |
| `docs/test-matrix.md` | 1.2.3 | Test definitions; TESTS NOT EXECUTED; NO-GO | Test planning and acceptance scenarios; not an independent policy or architecture authority. |
| `config/models.yaml` | 1.2.2 / schema 1.2.2 | Model role synchronization design approved; schema compatibility NOT VERIFIED; NOT IMPLEMENTED; TESTS NOT EXECUTED | Provider/model configuration authority. Its `baseline_version: 1.2.1` is retained historical metadata. Providers remain disabled / not activated. |
| `config/policy.yaml` | 1.2.1 / schema 1.2.1 | DESIGN REVISION APPROVED; NOT IMPLEMENTED; TESTS NOT EXECUTED | Canonical security, authorization and dispatch policy. Unchanged in the reviewed revisions. |
| `config/budgets.yaml` | 1.2.1 / schema 1.2.1 | DESIGN REVISION APPROVED; NOT IMPLEMENTED; TESTS NOT EXECUTED | Canonical budget configuration. Unchanged in the reviewed revisions. |
| `config/env.example` | 1.2.1 | Design example; NOT IMPLEMENTED; TESTS NOT EXECUTED | Environment template only; not a policy or secret authority. |
| `docs/registry/master-specification-registry.md` | v0.1 | DRAFT; NOT IMPLEMENTED; TESTS NOT EXECUTED; NOT INDEPENDENTLY REVIEWED | Registry/navigation proposal. Does not itself approve every indexed specification. |
| `docs/registry/adr-registry.md` | v0.2 | DRAFT | Decision inventory. CDR records are not yet mapped to original numbered ADRs. |
| `docs/registry/specification-consistency-audit-v1.0.md` | v1.0 | DRAFT repository-backed audit | Finding register; not a normative specification. |
| `docs/registry/version-supersession-map.md` | v0.1 | DRAFT | This map; no self-granted approval or supersession authority. |

## 4. Scoped change and supersession matrix

Status terms:
- **CONFIRMED SCOPED DECISION** — user-confirmed decision recorded in the ADR registry; scope is limited to the stated subject.
- **DOCUMENTED REVISION — APPROVAL SCOPE LIMITED** — later document/config revision exists and was authorized for documentation work, but must not be read as blanket approval of unrelated requirements.
- **UNCHANGED / NO SUPERSESSION RECORDED** — no evidence in the reviewed source set that the earlier authority was replaced.
- **PENDING RECONCILIATION** — source mapping or approval evidence is insufficient.

| Source / decision | Affected earlier baseline | Relationship | Current disposition | Required follow-up |
|---|---|---|---|---|
| CDR-001: fixed five-model role assignment (GPT Planner, Gemini Researcher, Claude Builder, Grok Reviewer, DeepSeek Verifier) | Earlier model-role descriptions and provider role mapping | CONFIRMED SCOPED DECISION; supersedes conflicting role assignments only | Reflected in `config/models.yaml` v1.2.2 and architecture role descriptions | Recover original ADR mapping; verify runtime schema/consumers; do not activate providers |
| CDR-002: Muse is on-demand External Strategy Advisor, outside fixed five-model team | Earlier Muse verifier/fixed-team descriptions | CONFIRMED SCOPED DECISION; supersedes conflicting Muse role assignment only | Reflected in model config; Muse is not a verifier fallback and is disabled | Recover original ADR mapping; runtime verification pending |
| CDR-003: GPT integrates reports and recommends but cannot replace user approval | Any text implying model recommendation/consensus grants approval | CONFIRMED SCOPED DECISION; clarifies approval boundary | Retained as governance invariant | Check all future approval and execution flows against canonical policy |
| CDR-004: user approval required for material architecture, budget, policy and irreversible external actions | Any conflicting implied autonomous authority | CONFIRMED SCOPED DECISION; clarifies approval boundary | Retained; does not grant approval for any specific future action | Each protected action still requires its own scoped approval |
| CDR-005: `task.required_roles` is the sole runtime source of per-task required roles | Provider-level legacy flags or fixed-team membership treated as task requirements | CONFIRMED SCOPED DECISION; supersedes conflicting task-role derivation only | Documented in config and architecture; runtime consumer proof pending | Runtime implementation and compatibility tests |
| CDR-006: missing required roles or required verification cannot be reported fully completed | Any weaker completion rule | CONFIRMED SCOPED DECISION; strengthens completion integrity | Documented in architecture v1.2.3 and test matrix v1.2.3 | Runtime enforcement, persistence/event ordering tests and independent review |
| Architecture v1.2.3 workflow completion integrity revision | Earlier architecture completion-state wording, where inconsistent with §6.1.1 | DOCUMENTED REVISION — scoped amendment; not blanket replacement of v1.2.1 | Completion predicate documented; NOT IMPLEMENTED / TESTS NOT EXECUTED | Confirm formal approval record if required; implement and test only under separate authorization |
| Test matrix v1.2.3 workflow completion scenarios | Earlier test planning content | Additive test-plan revision | 15 workflow completion scenarios documented; NOT RUN | Allocate canonical test IDs under approved ID governance and execute in controlled environment |
| Master Traceability / registry / audit documents added after v1.2.1 | v1.2.1 normative specifications | ADDITIVE GOVERNANCE DOCUMENTATION; no automatic supersession | DRAFT unless their own status says otherwise | Do not treat registry/audit statements as policy or implementation authority |
| `config/models.yaml` v1.2.2 | `config/models.yaml` v1.2.1 baseline | Scoped configuration revision for role synchronization | Schema version 1.2.2; `baseline_version: 1.2.1`; schema compatibility NOT VERIFIED | Validate schema and runtime consumers before any activation |
| `config/policy.yaml` v1.2.1 | v1.2.1 policy baseline | UNCHANGED / NO SUPERSESSION RECORDED | Remains canonical policy authority | Any future change needs separate review and approval |
| `config/budgets.yaml` v1.2.1 | v1.2.1 budget baseline | UNCHANGED / NO SUPERSESSION RECORDED | Remains canonical budget authority | Any future change needs separate review and approval |
| `docs/security-and-release.md` v1.2.1 | v1.2.1 security/release baseline | UNCHANGED / NO SUPERSESSION RECORDED | Remains the reviewed security/release specification | Reconcile only through explicit security change control |
| CDR-007 and CDR-008 | Historical REV-001 task scope | HISTORICAL / TASK-SCOPED; not a permanent architecture rule | Must not be applied as a standing restriction beyond their recorded task scope | Preserve provenance; no broad supersession effect |

## 5. Unresolved source and approval questions

1. The original numbered ADR records and their approval evidence have not been fully recovered. CDR-001–008 must not be assigned guessed ADR numbers.
2. The exact relationship between the original v1.2.1 architecture text and every later architecture section has not been exhaustively diffed at requirement level.
3. The v1.2.3 architecture/test-matrix revisions are recorded as documentation changes; this map does not infer blanket project-wide approval from their commits.
4. `config/models.yaml` v1.2.2 records approved model-role synchronization, but runtime schema compatibility and consumer behavior remain unverified.
5. No corresponding policy or budget revision was made in this scope. Their v1.2.1 versions remain canonical.
6. No global project release version is declared by this map.

## 6. Change-control requirements

Any future change that claims to amend or supersede an approved requirement must include:
1. exact source file, version, section and requirement identifier;
2. exact successor decision/specification and its owner;
3. relationship type: clarification, additive, amendment, partial supersession or full supersession;
4. explicit approval evidence and approving authority;
5. affected configuration, APIs/contracts, security controls, tests and implementation records;
6. migration/compatibility requirements and treatment of historical records;
7. verification evidence and effective version/commit;
8. status updates to the owning registry and this map.

Until those records exist, unresolved conflicts remain unresolved and must be handled by the owning authority with fail-closed behavior where security or authorization is involved.

## 7. Current disposition

- v1.2.1 baseline: preserved as historical approved baseline; not globally deleted or replaced.
- Scoped later decisions CDR-001–006: recorded as confirmed, with implementation/verification still pending.
- Architecture and test matrix v1.2.3: later scoped documentation revisions; not implementation evidence.
- Model configuration v1.2.2: scoped role synchronization revision; runtime compatibility NOT VERIFIED.
- Policy and budget configuration v1.2.1: unchanged canonical authorities.
- Complete requirement-level supersession coverage: NOT ESTABLISHED.
- Original ADR-to-CDR mapping: NOT ESTABLISHED.
- Independent review: NOT COMPLETED.
- Tests: NOT EXECUTED.
- Provider activation, paid dispatch, Runner, Release Apply, merge and production: NO-GO.
