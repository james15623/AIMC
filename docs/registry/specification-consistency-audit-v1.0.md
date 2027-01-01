# AIMC Specification Consistency Audit v1.0

> Status: DRAFT — repository-backed document review  
> Repository: `james15623/AIMC`  
> Branch: `docs/aimc-v1.2.2-role-sync`  
> Audit baseline HEAD: `84588adc9807400ece3b5120ba20bbc99ab959ed`  
> Scope: current `docs/`, `docs/registry/` and `config/` files read at the baseline HEAD  
> Code execution / local tests: NOT PERFORMED  
> Independent model reviews: NOT PERFORMED  
> Implementation: NOT VERIFIED  
> Release: NO-GO remains unchanged

## 1. Purpose and limits

This audit identifies cross-document inconsistencies, stale references, authority ambiguity and missing acceptance conditions in the repository snapshot. It is a documentation review, not a runtime security assessment, schema validation, local test run or independent multi-model review.

The audit does not modify policy, budget, provider configuration, source code, test source, branch protection, PR state or release state. Findings are recommendations until accepted through the owning change process.

## 2. Executive result

**Disposition: CONDITIONAL — corrective documentation/configuration decisions are required before treating the current repository as a coherent implementation baseline.**

The most material findings are:

1. The committed model-role configuration conflicts with the later fixed five-model role decision: Gemini remains a reserved provider, while Muse is still described as a verifier candidate.
2. The Run state machine does not explicitly state that completion requires every task's `task.required_roles`, required verification and acceptance conditions to be satisfied.
3. The Master Traceability Index points to an older baseline commit and its inventory omits the index file itself because it was created after that baseline.
4. The identifier inventory is explicitly partial; legacy API/test namespaces and local scenario labels must not be treated as globally unique IDs.
5. Registry drafts and the v1.2.1 approved design baseline coexist, but the repository lacks a single explicit change-control statement explaining how later architecture decisions supersede or amend that baseline.

No finding proves that an unsafe runtime path exists; implementation is not verified. These are specification-level risks that should be resolved before implementation claims.

## 3. Findings

### AUD-001 — Model-role configuration drift

**Severity: HIGH**  
**Status at audit baseline: OPEN; follow-up: PARTIALLY_RESOLVED**  
**Evidence:**
- `docs/registry/master-specification-registry.md` and `docs/registry/adr-registry.md` record the fixed roles: GPT Planner, Gemini Researcher, Claude Builder, Grok Reviewer, DeepSeek Verifier; Muse is an on-demand External Strategy Advisor and not part of the fixed five-model team.
- `config/models.yaml` assigns Google the `reserved_provider` role, places Muse under `candidates` as `verifier_candidate`, and includes Muse in `candidate_fallbacks` for the verifier role.
- `docs/architecture.md` also describes Google/Gemini as reserved and Muse as a candidate verifier.

**Risk:** A future implementer may follow the older config/architecture mapping rather than the later recorded role decision. Keeping Muse in a verifier-candidate namespace also blurs the boundary between an advisory model and a required verifier.

**Recommendation:** Treat the fixed five-model role decision and Muse advisor boundary as the intended project decision, subject to its recorded approval basis. Prepare a separate, exact-scope role-synchronization change for `config/models.yaml` and the affected architecture text. Do not edit protected configuration or activate providers as part of this audit. Keep all providers disabled until their separate verification and approval gates pass.

### AUD-002 — Run completion preconditions do not explicitly enforce required-role completeness

**Severity: HIGH**  
**Status at audit baseline: OPEN; follow-up: PARTIALLY_RESOLVED**  
**Evidence:** In `docs/architecture.md` §6.1, the transition `verifying → completed` requires only “No further approval/action is required”. The transition does not explicitly list completion of all task-required roles, required verifications, acceptance criteria and blocker checks. The registry/ADR decisions state that `task.required_roles` is the single runtime source of truth and missing required roles or verification must never be represented as complete.

**Risk:** The state-machine text is underspecified and could be implemented with a completion predicate weaker than the project decision. This is a specification gap, not evidence that an implementation currently bypasses the rule.

**Recommendation:** Amend the owning workflow/architecture specification in a separately reviewed change. Define the completion predicate explicitly: every task-required role has a valid persisted result; every required verification and acceptance criterion is satisfied; no blocking or unknown required outcome remains; and required approvals are valid. Missing required roles/verifications must yield partial, blocked or unverified status, never completed. Preserve the distinction between workflow completion and financial reconciliation.

### AUD-003 — Master Traceability Index baseline is stale and self-excluding

**Severity: MEDIUM**  
**Status: OPEN**  
**Evidence:** The current branch HEAD at audit time is `84588adc9807400ece3b5120ba20bbc99ab959ed`. The index records inventory baseline `632fe441a4dcdd3f34fa611172db7eec930638d5`, which predates the index commit. Its inventory lists seven registry documents and does not list `master-traceability-index.md` itself.

**Risk:** Readers may mistake the older snapshot for the current branch inventory or assume the index is absent from the current tree. The snapshot is internally understandable as a historical baseline, but its current navigational status is not explicit enough.

**Recommendation:** Update the index in a separate documentation commit: either pin it to the current post-commit tree and include itself, or explicitly label the existing inventory as a historical snapshot and add a current-tree inventory section. Record the exact commit used for each inventory. Do not claim a live/generated index unless a reproducible checker exists.

### AUD-004 — Global identifier uniqueness and namespace ownership remain unresolved

**Severity: HIGH**  
**Status: OPEN at initial audit; documentation follow-up: PARTIALLY_RESOLVED**  
**Evidence:** The v0.2 lexical inventory identified legacy `API-001..014` test identifiers and unresolved namespace collisions. The v0.3 semantic follow-up now classifies all 18 tracked files, 318 distinct identifier-shaped tokens, 208 test-matrix rows, 21 security controls, 26 E2E plan-local scenarios and 15 WF-COMP local scenarios. It confirms API/REL type-collision risks, distinguishes CDR repeated summary rows from new allocations, and records unresolved source references. Global uniqueness and ownership remain unproven.

**Risk:** Reusing the same identifier string for different object classes can cause ambiguous trace links, test evidence attachment and change-impact analysis.

**Recommendation:** Complete a repository-wide inventory before allocating or renaming identifiers. Define separate canonical namespaces for API contracts, tests, security controls, requirements, modules and ADRs. Preserve old IDs as explicit aliases/mappings; do not bulk-renumber existing records until all references and evidence are mapped. Register E2E scenario labels as formal tests only through the Test Registry process.

### AUD-005 — Approved v1.2.1 baseline and later design decisions lack an explicit supersession map

**Severity: MEDIUM**  
**Status at audit baseline: OPEN; documentation follow-up: PARTIALLY_RESOLVED**  
**Evidence:** Core architecture/configuration files identify v1.2.1 as DESIGN REVISION APPROVED. Registry documents were added later and record subsequent decisions, including the fixed model roles and requirements traceability design. The Master Specification Registry identifies a baseline commit from the earlier design stage, but the repository does not yet provide a complete, field-level map showing which later decisions amend, supersede or leave unchanged the v1.2.1 text.

**Risk:** Contributors may treat all text in the approved baseline as equally current, or may incorrectly treat a later draft registry entry as automatically superseding an approved requirement.

**Recommendation:** Create a controlled supersession/change-impact table. For each later decision, record its source, approval basis, affected file/section, whether it amends or supersedes the earlier baseline, and the required follow-up patch. Until then, resolve conflicts through the owning authority and explicit approval; do not infer precedence from commit date alone.

### AUD-006 — Role requirement semantics need separation between fixed team and per-task required roles

**Severity: MEDIUM**  
**Status at audit baseline: OPEN; follow-up: PARTIALLY_RESOLVED**  
**Evidence:** `config/models.yaml` uses provider-level `required_for_real_execution` and role-level `required`, while the later decision records `task.required_roles` as the single runtime source of truth.

**Risk:** A global provider flag may be misinterpreted as overriding task-level requirements, or optional-provider availability may be confused with whether a particular task requires a role.

**Recommendation:** Document that fixed team membership, provider activation eligibility, provider availability and per-task required-role selection are distinct concepts. The runtime completion decision must read `task.required_roles`; provider configuration may describe capability/availability but must not silently rewrite task requirements or substitute another model.

### AUD-007 — Security and verification plans are not execution evidence

**Severity: MEDIUM**  
**Status: OPEN — status clarification**  
**Evidence:** Security Control Traceability Matrix and End-to-End Security Verification Plan explicitly mark implementation and tests as not performed. `docs/test-matrix.md` also states tests are NOT RUN absent actual results and evidence.

**Risk:** The presence of detailed controls and scenarios may be mistaken for proof of enforcement or test coverage.

**Recommendation:** Preserve explicit NOT_IMPLEMENTED / NOT_RUN / NOT_REVIEWED labels until backed by immutable implementation and execution evidence. A documentation audit must not close security findings or change GO/NO-GO.

## 4. Consistency rules confirmed by this review

The following rules are mutually reinforcing and should remain invariant:

- `config/policy.yaml` is the single canonical Dispatch Gate and security policy authority.
- `config/budgets.yaml` owns budget configuration; unknown cost is not zero; paid dispatch requires valid caps and committed reservation.
- `config/models.yaml` describes provider/model configuration but cannot grant authorization or prove runtime verification.
- `task.required_roles` is the single runtime source of truth for required roles.
- GPT recommendation, Grok review, DeepSeek verification and any external model output are evidence inputs, never user approval.
- Muse is an on-demand External Strategy Advisor, not a fixed-team verifier or automatic substitute.
- Approval, permit issuance, execution outcome, workflow completion and cost reconciliation are distinct states.
- Model/tool/external content is untrusted and cannot expand permissions or override policy.
- Provider dispatch, Runner, Release Apply, commit/push/PR/merge and production release remain separately controlled.
- No blind retry follows an ambiguous external outcome.

## 5. Recommended remediation order

| Order | Finding | Proposed action | Change class |
|---|---|---|---|
| 1 | AUD-001 | Prepare role synchronization patch proposal for config and architecture | Protected config + docs; separate approval |
| 2 | AUD-002 | Clarify required-role completion predicate in owning workflow spec | Documentation change |
| 3 | AUD-003 | Refresh Master Traceability Index baseline/inventory | Documentation change |
| 4 | AUD-004 | Complete global ID inventory and namespace mapping | Registry design, then controlled migration |
| 5 | AUD-005 | Establish approved-decision supersession/change-impact map | Governance/registry documentation |
| 6 | AUD-006 | Define provider-vs-task role semantics | Documentation/config schema proposal |
| 7 | AUD-007 | Maintain evidence status and later execute gated tests | Test/implementation work under separate approval |

## 6. Review limitations

- Files reviewed: core architecture, security/release and test matrix; model, policy, budget and environment example configuration; master specification, ADR, conflict, global ID, security-control, E2E security and requirements traceability registries; master traceability index.
- The review is limited to the current branch snapshot and does not prove all historical branches, local files, external design notes or runtime behavior were inspected.
- No YAML schema validation, static analysis, `git apply --check`, unit/integration/security test or Windows filesystem test was run.
- No independent Claude, Grok, Gemini, DeepSeek or Muse report was received in this audit.
- No finding is marked closed based solely on this review.

## 7. Final status

| Dimension | Status |
|---|---|
| Repository document review | COMPLETED for the stated scope |
| Cross-document consistency | CONDITIONAL — findings open |
| Critical/high findings | 0 Critical; 2 High open, plus 1 High identifier-governance finding |
| Configuration changes | NOT MADE |
| Code changes | NOT MADE |
| Tests | NOT EXECUTED |
| Independent model review | NOT COMPLETED |
| Implementation | NOT VERIFIED |
| Paid dispatch / Runner / Release Apply / production | NO-GO |

This audit is a review artifact, not an approval to implement, activate, merge or release.


## 8. Follow-up change record — model role synchronization

This addendum records changes made after the original audit baseline. It does not rewrite the historical evidence or claim that runtime compatibility has been established.

### Repository changes

- `config/models.yaml` updated in commit `b5e3187c4c72cfeb1b91d809ad0e33933b6eb316`, then version metadata and legacy-flag semantics updated in commit `4b969e9a3ce94cc9f9c444e9db6a3ce6a0bf7aaf`.
- `docs/architecture.md` updated in commits `b89349780045dd9c581ccd5bb66f7b99d05a0352` and `a214f00301ced4ee3ac56f101e7d9c2c9279feb3`.

### Changes made

1. Provider role mapping now records OpenAI=Planner, Google=Researcher, Anthropic=Builder, xAI=Reviewer, DeepSeek=Verifier.
2. Muse is moved out of verifier-candidate/fallback configuration into a separate `advisors.muse` namespace with `external_strategy_advisor`, `on_demand`, disabled status and no role substitution.
3. Canonical `roles` entries no longer contain global `required` booleans or verifier fallback configuration.
4. `task.required_roles` is explicitly identified as the only runtime source of per-task role requirements.
5. Existing `required_for_real_execution` fields remain for compatibility but are explicitly marked deprecated, non-authoritative metadata.
6. `config/models.yaml` schema version is now 1.2.2; baseline version remains 1.2.1.
7. Architecture documentation is updated to version 1.2.2 for the approved role synchronization design.

### Remaining verification

- The repository snapshot contains no tracked application source code or dedicated YAML schema/parser for `config/models.yaml`; only configuration and documentation files are present.
- Compatibility of the new `advisors` namespace with any external/local loader is therefore **NOT VERIFIED**.
- No YAML parser/schema validation, unit test, integration test, provider connection test or runtime execution was performed.
- All providers remain disabled; credentials, network requests, paid dispatch, Runner and Release Apply remain outside scope.
- Legacy `required_for_real_execution` fields must be removed only after the actual consumer/schema migration is known and separately tested.

### Updated finding disposition

| Finding | Updated status | Closure condition |
|---|---|---|
| AUD-001 | PARTIALLY_RESOLVED | Confirm config schema/consumer compatibility and complete required tests |
| AUD-006 | PARTIALLY_RESOLVED | Prove all runtime consumers use `task.required_roles` only and ignore deprecated provider flags |

The role mapping conflict in the tracked configuration and architecture document has been corrected. The finding is not fully closed because runtime/schema compatibility and tests remain unverified.


## 9. Follow-up change record — workflow completion integrity

This addendum records the specification changes made after the original audit baseline. It does not claim that runtime enforcement or tests have been completed.

### Repository changes

- `docs/architecture.md` updated in commit `58766fb40bedb196f0d583b8f4eaa83974a488b3`.
- `docs/test-matrix.md` updated in commit `9b197da3ec0bb4dd2afc1643a1531f4f3994299b`.

### Changes made

1. Architecture §6.1 now requires the explicit §6.1.1 completion predicate before a Run can transition from `verifying` to `completed`.
2. Task completion now requires every role in `task.required_roles` to have a valid, persisted and accepted result for the same task/attempt.
3. Required verification and every acceptance criterion must pass against persisted evidence.
4. Missing, pending, unavailable, timed-out, failed, malformed, rejected or inconclusive required outcomes prevent completion.
5. Required approval must be valid, unexpired, unrevoked and bound to the correct scope.
6. Run completion requires all in-scope tasks and Run-level criteria to pass. Partial task outcomes cannot be promoted to Run completion.
7. Mutating `task.required_roles` after execution begins requires a new task revision/attempt and audit record.
8. Workflow completion remains separate from provider charge reconciliation.
9. The test matrix now includes 15 local workflow completion scenarios, including missing roles, unavailable providers, attempted role substitution, failed verification, incomplete acceptance criteria, invalid approvals, partial Runs and premature terminal events.

### Remaining verification

- No application source/runtime implementation is present in the inspected repository tree to verify that the completion predicate is enforced.
- The `WF-COMP-Sxx` labels are local scenario references, not globally registered Test IDs; global identifier reconciliation remains open under AUD-004.
- No unit, integration, database, mock or provider test has been executed.
- No independent model review has been completed for these changes.
- No provider was enabled; no network request, paid dispatch, Runner, Release Apply, PR, merge or production release was performed.

### Updated finding disposition

| Finding | Updated status | Closure condition |
|---|---|---|
| AUD-002 | PARTIALLY_RESOLVED | Implement the predicate in runtime state transitions, execute all applicable workflow completion scenarios, verify durable persistence/event ordering, and complete independent review |

The documentation ambiguity is corrected. AUD-002 remains open for implementation and evidence; it is not closed by a specification-only change.


## 10. AUD-005 follow-up — draft version supersession map

**Follow-up source snapshot:** `f424d5142b90c9359e01de50ec72db588c989746`  
**New document:** `docs/registry/version-supersession-map.md`  
**Document status:** DRAFT — DOCUMENTATION RECONCILIATION ONLY  
**Runtime / tests:** NOT IMPLEMENTED / NOT VERIFIED / NOT EXECUTED  
**Independent review:** NOT COMPLETED

### Changes recorded

1. Added a version and authority ledger for the v1.2.1 security/release specification, v1.2.3 architecture and test matrix, v1.2.2 model configuration, and the unchanged v1.2.1 policy and budget configurations.
2. Distinguished scoped user-confirmed decisions CDR-001–006 from draft registries, later documentation revisions and historical task-scoped CDR-007/008.
3. Recorded which changes are scoped clarifications/amendments and which source authorities remain unchanged; commit chronology is explicitly not treated as supersession authority.
4. Recorded unresolved original ADR-to-CDR mapping, incomplete requirement-level diff coverage and outstanding approval evidence.
5. Preserved NO-GO for provider activation, paid dispatch, Runner, Release Apply, merge and production.

### Updated finding disposition

| Finding | Documentation follow-up | Remaining closure condition |
|---|---|---|
| AUD-005 | PARTIALLY_RESOLVED — draft supersession/change-impact map created | Recover original ADRs and approval evidence; complete requirement-level source diff; obtain required independent review and explicit approval of any normative supersession; update owning specifications/registries as approved |

The new map is a draft traceability artifact. It does not itself approve project-wide supersession, amend canonical policy or budget configuration, establish implementation, or close AUD-005.


## 11. AUD-005 follow-up — original ADR source recovery

> Recovery baseline: `2d1699bec7ffe5963caaa71060740bc3ed540ac6`  
> ADR registry follow-up commit: `707bc263b451d46a6f10cce76aef8332d0fee516`  
> Result: SOURCE RECORDS NOT RECOVERED; CDR-001–008 REMAIN UNMAPPED.

A bounded GitHub ref audit was performed:
- The current feature branch tree was complete (18 tracked files; GitHub reported no tree truncation) and all tracked files were inspected for individual ADR records and ADR/CDR identifiers.
- The earlier refs `docs/aimc-v1.1-design-baseline`, `docs/aimc-v1.2-design-revision` and `main` were inspected. Their trees each contain 8 files and no standalone ADR record or ADR registry files. Their architecture, security/release and test-matrix documents contain no ADR/CDR identifiers.
- No individual numbered ADR source record or per-record approval evidence was recovered from those refs.
- CDR-001–006 remain conversation-backed decisions reflected in current design/config documents, but no originating numbered ADR can be proven. CDR-007/008 remain historical REV-001 task-scoped records.
- The ADR registry records each CDR as UNMAPPED, prohibits guessed IDs, and notes the ADR-181 inventory discrepancy between the global ID inventory and the current ADR range table.

This follow-up narrows the evidence gap but does not close AUD-005. The audit does not cover private exports, untracked local files, external documents, unreachable deleted Git objects or conversation records not represented in Git. No original ADR has been recreated, no new ADR ID allocated, and no CDR has been ratified as a new ADR.

Closure still requires original source and approval evidence, exact requirement-level supersession review, and independently verified bidirectional links. If historical sources remain unavailable, the user must explicitly decide whether to ratify selected CDRs as new canonical records; such ratification is not historical recovery.

Implementation: NOT IMPLEMENTED. Tests: NOT EXECUTED. Independent review: NOT COMPLETED. AUD-005: PARTIALLY_RESOLVED; NOT CLOSED. Release posture remains NO-GO.


## 12. AUD-004 follow-up — semantic identifier classification

> Input snapshot: `87dbf7ac6cf82731444343769c977cf278371407`  
> Global ID Registry follow-up commit: `667b78a3f24d0e183cbca28e8cbf7c4b3983dffd`  
> Result: DOCUMENTATION-LEVEL SEMANTIC CLASSIFICATION RECORDED; GLOBAL UNIQUENESS NOT ESTABLISHED.

The Global ID & Legacy Mapping Registry was advanced to v0.3 with a semantic classification appendix. The follow-up:
- inspected all 18 tracked files at the pinned feature-branch snapshot;
- distinguished record definitions, references, ranges, proposed examples and plan-local scenarios;
- classified 208 Test Matrix scenario rows across 13 legacy families, 21 security controls, 26 E2E plan-local scenarios and 15 WF-COMP local scenarios;
- confirmed API-001–014 and REL-001–020 are legacy test-case IDs whose visible forms conflict with proposed API endpoint and release-record namespaces;
- recorded CDR-001–008 as repeated in a mapping summary within the same registry, not as duplicate allocations;
- retained AUD and SCA as distinct audit finding families with unresolved global ownership/lifecycle rules;
- retained ADR range placeholders, ADR-181 discrepancy and source-recovery gaps as UNVERIFIED;
- kept TEST-* migration examples and other proposed namespace examples unallocated.

The 318-token figure is a lexical count of identifier-shaped strings, including references, range endpoints and examples. It is not a count of canonical records and does not prove uniqueness. No validator, parser, reference resolver, automated test or migration was implemented or executed.

| Finding | Updated disposition | Remaining closure work |
|---|---|---|
| AUD-004 | PARTIALLY_RESOLVED — repository-wide semantic classification and collision dispositions documented | Approve namespace ownership and migration policy; recover unresolved source records; implement deterministic validator; run positive/negative tests; independent review |

AUD-004 remains OPEN for implementation/validation purposes and is not closed. No IDs were renamed, allocated, retired or migrated. Tests remain NOT EXECUTED. Independent review remains NOT COMPLETED. Release posture remains NO-GO.


## 13. AUD-004 follow-up — identifier validation specification

> Source snapshot reviewed: `d1fc3902b09f9ea6daa210235861552ba8fb723d`  
> Validation specification commit: `e786665f391f885c52bf245c1db1949297e5bea1`  
> Global ID Registry follow-up commit: `1b1d1f28c826b09fddb9ab4b886a689747622c4d`

A draft `docs/registry/identifier-validation-specification.md` v0.1 has been added. It specifies a proposed deterministic, fail-closed validation contract, including canonical record metadata, occurrence classification, syntax by approved type, duplicate and owner checks, typed reference resolution, range semantics, legacy alias/migration lifecycle, collision/scope rules and machine-readable PASS / FAIL / BLOCKED / NOT_RUN outcomes.

The specification explicitly addresses:
- API-001–014 as legacy test identifiers, not API endpoint identifiers;
- REL-001–020 as legacy test identifiers, with release-record namespace still undecided;
- AUD and SCA as distinct finding families with ownership/lifecycle decisions pending;
- E2E and WF-COMP labels as plan-local scenarios, not automatically canonical TEST records;
- CDR-001–008 remaining distinct from numbered ADRs absent source and approval evidence.

The specification includes six positive and fifteen negative fixture expectations. They are design fixtures only; none were executed. It does not approve any namespace policy, allocate or reserve IDs, authorize migration, or establish global uniqueness. Existing identifiers remain unchanged.

| Finding | Updated documentation disposition | Remaining closure work |
|---|---|---|
| AUD-004 | PARTIALLY_RESOLVED — semantic classification, collision dispositions and draft validation contract recorded | Obtain explicit namespace/owner/status policy approval; recover unresolved sources; implement validator; execute positive/negative tests against complete tree; independent review |

AUD-004 remains OPEN for implementation and validation purposes. Validator implementation is NOT IMPLEMENTED; fixtures/tests are NOT EXECUTED; global uniqueness is NOT ESTABLISHED; independent review is NOT COMPLETED. Release posture remains NO-GO.


## 14. AUD-004 follow-up — namespace governance decision proposal

> Proposal: `docs/registry/namespace-governance-decision.md` v0.1  
> Proposal commit: `89189d99fc26db9cb744a0a8b10e1fa835f5ca62`  
> Validator specification dependency update: `56a7403b883a7bda98f78d2de84821a791c5bfc7`  
> Global ID Registry clarification: `b9fb1c5a04570a5a40f715c37dbe53b039b20638`

A namespace governance decision proposal has been added. It recommends a canonical namespace catalogue, owner registry model, separate lifecycle/approval/migration states, legacy test compatibility boundaries and explicit decision gates NG-01–NG-10.

Key recommendations (all pending approval):
- API endpoints use domain-qualified API IDs; current API-001–014 remain legacy test IDs.
- TEST-DOMAIN-NNN is the proposed future canonical test form; no legacy migration is authorized.
- REL-001–020 remain legacy tests; RLS-NNN is the preferred candidate release-record form, not approved or allocated.
- AUD and SCA remain separate audit-owned families.
- E2E and WF-COMP remain plan-local scenario keys.
- CDR remains distinct from ADR pending source/approval evidence.
- Every canonical record has one authoritative owner; derived views link to source records.

The Global ID Registry was clarified to state that its earlier REL-NNN release example and alias examples are draft/illustrative, not approved policy or active mappings. The Identifier Validation Specification now explicitly depends on project-owner approval and a versioned policy manifest.

| Finding | Current disposition | Remaining closure work |
|---|---|---|
| AUD-004 | PARTIALLY_RESOLVED — semantic inventory, collision dispositions, validation contract and governance proposal documented | Obtain explicit decisions on NG-01–NG-10; publish approved policy manifest; recover unresolved source records; implement validator; execute fixtures against complete tree; independent review |

All NG-01–NG-10 items remain PENDING. No IDs were changed, allocated, reserved, deprecated or migrated. Namespace policy remains NOT APPROVED; validator NOT IMPLEMENTED; tests NOT EXECUTED; global uniqueness NOT ESTABLISHED; independent review NOT COMPLETED. AUD-004 remains OPEN for implementation/validation purposes.


## 15. AUD-004 follow-up — namespace governance approved

> Approval date: 2027-01-01  
> Approved decision record: `docs/registry/namespace-governance-decision.md` v1.0  
> Normative policy manifest: `docs/registry/namespace-policy.yaml` v1.0.0  
> Approval scope: NG-01–NG-10 only

The project owner approved all ten namespace governance recommendations as proposed. The approved policy manifest is now the normative source for namespace syntax, ownership, legacy compatibility, local-scope treatment, uniqueness policy and lifecycle/approval/migration state separation.

The approved decisions establish:
- `API-<DOMAIN>-NNN` for future API endpoints; API-001–014 remain legacy test IDs.
- `TEST-<DOMAIN>-NNN` for future canonical tests; legacy test IDs remain unchanged pending separate migration approval.
- `RLS-NNN` for future release records; REL-001–020 remain legacy test IDs.
- AUD and SCA as distinct owner-scoped finding families.
- E2E-SNN and WF-COMP-SNN as plan-local scenario keys.
- CDR as distinct from ADR; CDR-001–008 remain unmapped absent source evidence.
- One authoritative owner per canonical record; derived views link to source.
- Separate record lifecycle, approval and migration state dimensions.
- Global uniqueness for canonical identifier strings, with plan-local keys scoped to their declared owner.
- No allocation, reservation, renumbering, retirement or migration of existing identifiers under this approval.

| Finding | Current disposition | Remaining closure work |
|---|---|---|
| AUD-004 | PARTIALLY_RESOLVED — semantic classification, validation contract and namespace policy approved and published | Recover unresolved source records; implement validator against approved manifest; execute positive/negative fixtures against complete tree; verify global uniqueness; independent review |

The approval closes the policy-decision gate only. It does not establish repository-wide uniqueness or prove that the current identifier inventory is complete. Validator NOT IMPLEMENTED; fixtures/tests NOT EXECUTED; independent review NOT COMPLETED. No identifier migration occurred. Runtime enforcement, PR, merge, release, provider activation, paid dispatch, Runner and production remain outside this approval scope.

This section supersedes the pending-policy statements in earlier AUD-004 follow-up sections as the current disposition. Those sections remain historical records of the state at the time they were written.


## 16. AUD-004 follow-up — first validator implementation

> Implementation guide: `docs/registry/identifier-validator-implementation.md` v0.1  
> Validator: `tools/identifier_validator.py`  
> Discovery scanner: `tools/identifier_inventory_scanner.py`  
> Structured registry template: `docs/registry/identifier-records.template.yaml`  
> Unit tests: `tests/test_identifier_validator.py`, `tests/test_identifier_inventory_scanner.py`  
> Runtime dependency: `requirements-validator.txt`  
> Implementation snapshot before this audit update: `cea1082cfc0ed1da74a6d490e91f81d4d8d43cdd`

A standalone first implementation and discovery scanner have been added to the feature branch. The scanner reads Git-tracked text files and emits identifier-shaped occurrences as UNCLASSIFIED. The validator consumes an explicitly reviewed structured registry and fails closed on incomplete coverage, unclassified occurrences, unapproved policy, invalid record syntax/type/owner, duplicate IDs, invalid references, local-key collisions, unapproved domains, unapproved canonical allocation, unsupported aliases and invalid source paths.

The implementation intentionally does not infer canonical records from lexical occurrences. A human-reviewed occurrence ledger and complete structured registry are required before a global PASS. Domain-qualified canonical IDs remain blocked until a policy-owned domain catalogue is approved. Alias resolution remains disabled. Existing identifiers have not been changed.

| Finding | Current disposition | Remaining closure work |
|---|---|---|
| AUD-004 | PARTIALLY_RESOLVED — namespace policy approved; standalone scanner and structured-registry validator implemented in feature branch; unit tests written | Execute unit tests in a controlled checkout; perform full tracked-file scan; manually classify every occurrence; populate and independently review the authoritative registry; resolve source gaps; prove global uniqueness; independent review |

Evidence boundary:
- Code and test files are committed, but no test command has been executed in this session.
- The structured identifier registry is a template only and is not populated.
- No global PASS has been produced; repository-wide uniqueness remains NOT ESTABLISHED.
- No CI workflow, runtime AIMC integration, provider activation, paid dispatch, Runner, PR, merge, release or production action has occurred.
- AUD-004 remains PARTIALLY_RESOLVED and release posture remains NO-GO.


## 17. AUD-004 follow-up — validator hardening and occurrence-level coverage

> Validator hardening snapshot: `a229dd38c8203f88493d7bc88b204fd0cbf97fd2`
> Policy source: `docs/registry/namespace-policy.yaml` v1.0.0

The first implementation was hardened before any execution claim:
- The validator now requires an occurrence ledger whose row count exactly matches the scanner occurrence count.
- Every occurrence must have a source path, positive line/column, explicit classification and valid target linkage where applicable.
- Canonical definitions must point to the authoritative source path; references must have matching reference records; plan-local occurrences must resolve to their declared scope.
- Range, example, historical and external classifications require a reason. Unclassified and alias-definition occurrences block global PASS.
- Canonical allocations require ACCEPTED lifecycle plus APPROVED state, approval reference and scope.
- Legacy test IDs are constrained to the audited prefix ranges and the Legacy Test Matrix owner.
- The registry source commit must match the checked-out Git HEAD when the CLI is run.
- Domain tokens can be accepted only from an APPROVED policy-owned `domain_catalogue`; the structured registry cannot self-authorize domains.
- Additional tests cover policy-owned domains, self-declared domains, aliases, canonical allocation approval, commit binding, occurrence coverage and plan-local misuse.

The test suite currently contains 19 validator unit tests and 4 scanner unit tests by source inspection. This is a count of test methods, not a result. None has been executed in this session.

| Finding | Current disposition | Remaining closure work |
|---|---|---|
| AUD-004 | PARTIALLY_RESOLVED — policy approved; scanner and fail-closed validator implemented and hardened in feature branch; unit tests written | Execute tests; scan pinned complete tree; manually review every occurrence; populate authoritative registry; independent review; prove global uniqueness; close unresolved historical source gaps |

No global PASS has been generated. No local test execution, CI integration, runtime integration, ID allocation, migration, PR, merge, release or production action has occurred. AUD-004 remains PARTIALLY_RESOLVED and release posture remains NO-GO.


## 18. AUD-004 follow-up — pre-execution implementation review

> Current validator source snapshot before this audit entry: `d31b00601470c26b0bd8b9bec6495d524a3d864a`
> Current test source inspection: 19 validator test methods and 4 scanner test methods

A further source-level review hardened malformed-input handling, requires the validator registry's source commit to match Git HEAD, prevents the record registry from self-approving domain tokens, checks the audited legacy test ranges and owner, blocks alias declarations, and requires an occurrence ledger matching the scanner's occurrence count.

This review is source inspection only. It is not Python syntax validation, unit-test execution, runtime integration, independent code review or proof of correctness.

| Control | Source-level state |
|---|---|
| Missing or malformed input | BLOCKED path implemented |
| Git HEAD mismatch | BLOCKED path implemented |
| Incomplete inventory / coverage | BLOCKED path implemented |
| Unclassified occurrences | BLOCKED path implemented |
| Canonical ID approval evidence | BLOCKED path implemented |
| Domain approval | Requires policy-owned APPROVED catalogue |
| Alias resolution | Disabled / BLOCKED |
| Legacy ranges and owner | Checked against current audited matrix ranges |
| Duplicate IDs / references / local scopes | Validation code and test cases present |

Remaining work is unchanged: execute tests in a controlled checkout, run the scanner against the exact pinned repository commit, manually classify all occurrences, populate and independently review the authoritative registry, resolve historical source gaps, and obtain independent review. No global PASS has been generated. AUD-004 remains PARTIALLY_RESOLVED; release posture remains NO-GO.


## 19. AUD-004 follow-up — canonical lifecycle compatibility

> Validator source: `tools/identifier_validator.py`
> Specification: `docs/registry/identifier-validation-specification.md` v0.4
> Implementation guide: `docs/registry/identifier-validator-implementation.md`

A source-level edge case was corrected: approved canonical identifiers may legitimately transition from ACCEPTED to DEPRECATED, RETIRED or HISTORICAL. The validator now permits these lifecycle states only when original APPROVED allocation evidence, approval reference and scope remain present. DRAFT, PROPOSED and UNRESOLVED canonical entries remain blocked from being treated as allocated IDs.

A regression test was added for an approved deprecated canonical record. Current test-method count by source inspection is 20 validator tests and 4 scanner tests (24 total); none has been executed.

This is a source/specification refinement only. No local test execution, registry population, global uniqueness proof, independent review, CI/runtime integration, ID allocation or migration occurred. AUD-004 remains PARTIALLY_RESOLVED.


## 20. AUD-004 follow-up — namespace lookup and occurrence integrity hardening

> Validator source: `tools/identifier_validator.py`
> Scanner source: `tools/identifier_inventory_scanner.py`
> Implementation guide: `docs/registry/identifier-validator-implementation.md`

Source review identified and corrected a namespace/entity-type lookup mismatch. Canonical namespace lookup now uses the namespace catalogue key (e.g. `API`), while entity type is checked separately (e.g. `API_ENDPOINT`). Regression coverage was added.

The validator now also:
- verifies each occurrence ledger coordinate against the actual source content;
- performs a fresh repository scan in the CLI and compares the complete occurrence-key multiset with the reviewed ledger, rather than trusting counts alone;
- blocks validation when tracked working-tree changes exist, so scan contents cannot silently diverge from the pinned Git HEAD;
- adds regression coverage for API namespace/entity-type mapping, incorrect source coordinates and occurrence-ledger mismatch.

Current unit-test method count by source inspection: 23 validator tests and 4 scanner tests (27 total). These are written tests, not executed results.

No local test command has been executed. The authoritative registry is not populated, full semantic classification is not complete, and global uniqueness is not established. AUD-004 remains PARTIALLY_RESOLVED.
