# AIMC ADR Registry v0.3

> Status: DRAFT  
> Implementation: NOT IMPLEMENTED  
> Tests: NOT EXECUTED  
> Review: NOT INDEPENDENTLY REVIEWED

## 1. Purpose and authority

This registry indexes Architecture Decision Records (ADRs). An ADR number or draft does not mean the decision is accepted. Only an explicitly recorded decision with its approval basis and scope may be treated as an accepted project decision.

The user retains final approval for material architecture, security, budget, policy and irreversible external operations. GPT integrates evidence and recommends; it does not approve on the user's behalf.

## 2. ADR lifecycle

| Status | Meaning | Implementation authority |
|---|---|---|
| PROPOSED | Design option raised | No |
| PENDING_REVIEW | Awaiting technical, security or independent review | No |
| CONDITIONALLY_ACCEPTED | Accepted only within stated conditions | Only within satisfied conditions |
| ACCEPTED | Explicitly accepted by the authorized decision owner | Yes, within scope |
| REJECTED | Not accepted | No |
| SUPERSEDED | Replaced by a later decision | No; follow successor |
| DEPRECATED | Retained for history, no longer recommended | No |
| UNVERIFIED | Original record or exact status not yet recovered | No |

Review outcome and approval status are separate. A reviewer PASS does not constitute user approval. A test PASS does not constitute architecture approval.

## 3. Known ADR ranges

The following range index reflects topics previously proposed in design discussions. Unless an explicit acceptance record is identified below, entries in these ranges are PROPOSED, not accepted. Range membership is not proof that every individual ADR exists or has a complete title and rationale.

| Range | Topic | Provisional status |
|---|---|---|
| ADR-001–006 | Integration Architecture | PROPOSED |
| ADR-007–012 | API Gateway & API Architecture | PROPOSED |
| ADR-013–027 | Individual records not recovered | UNVERIFIED |
| ADR-028–036 | Provider & Model Orchestration | PROPOSED |
| ADR-037–044 | Autonomous Research & Business Discovery | PROPOSED |
| ADR-045–053 | Self-Optimization | PROPOSED |
| ADR-054–061 | External AI Ecosystem Intelligence | PROPOSED |
| ADR-062–071 | Identity & Access Management | PROPOSED |
| ADR-072–081 | Tool Registry & Permission | PROPOSED |
| ADR-082–090 | Configuration Management | PROPOSED |
| ADR-091–100 | Disaster Recovery & Backup | PROPOSED |
| ADR-101–110 | Interface & Contract Registry | PROPOSED |
| ADR-111–120 | System Architecture Consolidation | PROPOSED |
| ADR-121–130 | Central Emergency Control | PROPOSED |
| ADR-131–140 | Database & Migration Management | PROPOSED |
| ADR-141–150 | Integrated Test & Quality Management | PROPOSED |
| ADR-151–170 | Individual records not recovered | UNVERIFIED |
| ADR-171–180 | API Registry | PROPOSED |

Do not invent missing ADR titles or decision text. Recover original records and reconcile duplicates before treating this index as complete.

## 4. Confirmed Decision Register (conversation-backed)

These decisions were explicitly confirmed by the user in the project discussion. They are recorded separately from the provisional numbered ADR ranges because their original ADR text and exact ADR mapping have not yet been reconciled.

| Decision ID | Confirmed decision | Scope / limitation |
|---|---|---|
| CDR-001 | Fixed five-model roles: GPT Planner, Gemini Researcher, Claude Builder, Grok Reviewer, DeepSeek Verifier | AIMC core collaboration roles |
| CDR-002 | Muse is an on-demand External Strategy Advisor, not part of the fixed five-model execution team | Advisory use only |
| CDR-003 | GPT integrates reports and recommends a decision, but cannot replace user approval | Decision governance |
| CDR-004 | User approval remains required for material architecture, budget, policy and irreversible external actions | Applicable approval policies still govern |
| CDR-005 | `task.required_roles` is the single runtime source of truth for required roles | Workflow / orchestration |
| CDR-006 | Missing required roles or required verification must not be represented as fully completed | Workflow / quality |
| CDR-007 | REV-001 second-stage scope was limited to four named files and prohibited commit, push, PR and merge at that stage | Historical, task-scoped authorization; not a permanent prohibition |
| CDR-008 | REV-001 selected M3 A: retain scope and defer separate execution-state and substitute-model proposals | REV-001 only |

CDR-007 is historical and must not be interpreted as overriding later, separately granted authorization. Current GitHub actions require their own explicit scope.

## 5. Decision priority and conflict handling

1. System safety constraints and applicable security policy cannot be overridden by model output.
2. Explicit user-approved decisions apply only within their recorded scope.
3. An accepted ADR takes precedence over an unaccepted proposal on the same subject.
4. New evidence may trigger review; it does not silently rewrite an accepted decision.
5. Conflicting ADRs must be resolved by a new, explicitly approved decision that records the superseded records.
6. Model agreement, reviewer verdicts and verifier reports are evidence inputs, not user authorization.

## 6. Required ADR record format

Each individual ADR should include:
- ID, title, status, dates and decision owner.
- Context and problem statement.
- Decision and scope.
- Alternatives and trade-offs.
- Consequences, risks and rollback considerations.
- Dependencies and affected modules/contracts.
- Required reviews and their actual results.
- User approval reference and exact scope, when required.
- Implementation references, test IDs and evidence.
- Supersedes / superseded-by links.

Suggested YAML skeleton:

```yaml
adr_id: "ADR-XXX"
title: "Decision title"
status: "PROPOSED"
decision_owner: "USER"
proposed_by: "GPT"
context:
  problem: ""
decision:
  summary: ""
  scope: []
alternatives: []
consequences:
  positive: []
  negative: []
  risks: []
dependencies:
  depends_on: []
  affects: []
governance:
  requires_user_approval: true
  approval_reference: null
  approval_scope: null
reviews:
  claude: "NOT_REVIEWED"
  grok: "NOT_REVIEWED"
  deepseek: "NOT_VERIFIED"
implementation:
  status: "NOT_IMPLEMENTED"
  files: []
  tests: []
supersedes: []
superseded_by: []
evidence: []
```

## 7. Reconciliation work still required

- Recover the original text and titles for all numbered ADRs.
- Confirm gaps and duplicates in ADR-013–027 and ADR-151–170.
- Map CDR-001–008 to individual ADRs only after reviewing their exact text.
- Separate task-scoped authorizations from enduring architecture decisions.
- Review dependencies and contradictions against the Master Specification Registry.
- Do not mark an ADR ACCEPTED solely because it appeared in a prior design draft.

## 8. Registry acceptance criteria

- Every numbered ADR has a recoverable source or is explicitly UNVERIFIED.
- Status and approval evidence are explicit.
- Supersession links are bidirectional and consistent.
- Every accepted decision has a defined scope and owner.
- Reviews, tests and implementation evidence are not conflated with approval.


## 9. ADR source-recovery audit (2027-01-01)

> Audit baseline commit: `2d1699bec7ffe5963caaa71060740bc3ed540ac6`  
> Scope: all tracked files on the feature branch, plus the available earlier project branches listed below.  
> Result: INDIVIDUAL ADR SOURCE RECORDS NOT RECOVERED.  
> Mapping: CDR-001–008 remain UNMAPPED.  
> This is a bounded repository/ref audit, not proof that no external conversation export or untracked local copy exists.

### 9.1 Repository and ref coverage

The feature-branch Git tree was fetched recursively at the audit baseline. GitHub reported `truncated: false` and 18 tracked files. All 18 tracked files were fetched and scanned for individual ADR headings and ADR/CDR identifier occurrences.

Findings:
- No standalone individual ADR files or individual ADR record headings were present.
- `docs/registry/adr-registry.md` contains only provisional ADR range entries and the separate CDR-001–008 register; it does not contain the full individual ADR records or per-record approval evidence.
- `docs/registry/specification-conflict-audit.md` identifies ADR-013–027 and ADR-151–170 as unrecovered.
- `docs/registry/global-id-legacy-mapping-registry.md` records CDR-001–008 as distinct from numbered ADRs until explicit mapping is established.
- `docs/registry/version-supersession-map.md` explicitly prohibits guessed CDR-to-ADR assignment.

Earlier available refs were also checked:
- `docs/aimc-v1.1-design-baseline` at `036072d17bd65016f48d971200a2658ffd4e1dee`: tree contains 8 tracked files and no separate ADR registry or ADR record files. Its architecture, security/release and test-matrix files contain no ADR/CDR identifiers.
- `docs/aimc-v1.2-design-revision` at `bb1affee7fa0f68a263ec393618c244f44d0a6b3`: tree contains 8 tracked files and no separate ADR registry or ADR record files. Its architecture, security/release and test-matrix files contain no ADR/CDR identifiers.
- `main` at `cab08ea3fef1dca97d9ffbe4b5f623dd3381900e`: tree contains 8 tracked files and no separate ADR registry or ADR record files. Its architecture, security/release and test-matrix files contain no ADR/CDR identifiers.

The branch/ref audit does not cover deleted objects no longer reachable from the available refs, private exports, external documents, local untracked files or conversation records not represented in Git. No claim is made that those sources were searched.

### 9.2 CDR-to-ADR reconciliation result

| CDR | Decision scope recorded in this registry | Candidate thematic area (not an ID assignment) | Mapping result | Evidence gap |
|---|---|---|---|---|
| CDR-001 | Fixed five-model role assignment | Provider & Model Orchestration; ADR-028–036 is only a provisional range label | UNMAPPED | No individual ADR text, exact title, approval reference or supersession record recovered |
| CDR-002 | Muse as on-demand External Strategy Advisor | Provider & Model Orchestration; possible thematic overlap only | UNMAPPED | No individual ADR text or evidence that any numbered ADR specifically decided Muse's status |
| CDR-003 | GPT recommends but does not replace user approval | Cross-cutting decision governance | UNMAPPED | No unique numbered ADR record or approval-evidence link recovered |
| CDR-004 | User approval for material architecture, budget, policy and irreversible external actions | Cross-cutting governance/security | UNMAPPED | Existing policy documents define controls, but no source evidence ties this CDR to a specific numbered ADR |
| CDR-005 | `task.required_roles` is the single runtime source of truth | Workflow / model orchestration | UNMAPPED | Architecture/config reflect the decision, but no individual ADR source record or exact numbered mapping recovered |
| CDR-006 | Missing required roles/verification cannot be represented as complete | Workflow completion integrity | UNMAPPED | Architecture and test-matrix revisions document the rule, but do not establish an originating ADR ID |
| CDR-007 | REV-001 task-scoped authorization boundary | Historical task authorization | UNMAPPED / TASK-SCOPED | No individual ADR record; must not be converted into a standing architecture decision |
| CDR-008 | REV-001 M3 A scope selection | Historical task-scoped decision | UNMAPPED / TASK-SCOPED | No individual ADR record; preserve only as REV-001 provenance unless a source record is recovered |

The thematic labels above are search hints only. They are not proposed mappings, and no ADR number is assigned to any CDR. In particular, a broad topic range marked PROPOSED cannot serve as evidence that an individual decision exists or was approved.

### 9.3 Identifier-range discrepancy

The ADR range table in this document lists ADR-001–180, with gaps, while the global ID inventory records an observed upper identifier of ADR-181. No individual ADR-181 source record was recovered in the current tracked tree. This is recorded as an UNVERIFIED inventory discrepancy, not evidence that ADR-181 is a valid accepted record or that the range should be extended automatically.

### 9.4 Closure conditions

AUD-005's ADR-recovery portion remains OPEN until:
1. An original source record for each claimed ADR is recovered with its exact ID and content.
2. Its decision owner, status, scope and approval evidence are verified independently.
3. CDR-to-ADR links are made only where the record text and approval provenance support the mapping.
4. Supersession links and affected requirements are checked bidirectionally.
5. Unrecovered records remain UNVERIFIED; missing IDs are not allocated by inference.

If the original ADR records cannot be recovered, the user may choose to ratify selected CDRs as new canonical decision records through an explicit approval process. That would be a new governance action, not historical recovery, and must not reuse an unverified historical ADR number without a separately approved ID decision.
