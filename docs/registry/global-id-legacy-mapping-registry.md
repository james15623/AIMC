# AIMC Global ID & Legacy Mapping Registry v0.2

> Status: DRAFT — INVENTORY BASELINE RECORDED  
> Repository inspection: ALL 17 TRACKED FILES AT BASELINE COMMIT INSPECTED  
> Identifier migration: NOT EXECUTED  
> Collision-free status: NOT ESTABLISHED  
> Automated validator / tests: NOT IMPLEMENTED / NOT EXECUTED  
> Inventory baseline commit: `cd8f5ac1c6519866c33bf7e69685d4c99719ff89`

## 1. Purpose

This registry defines identifier namespaces and a safe migration policy for AIMC requirements, architecture decisions, modules, APIs, data entities, contracts, security controls, tests, implementation evidence and releases.

It also records legacy identifiers found in the currently inspected repository files. It does not silently rename existing identifiers or assert global uniqueness before a complete inventory is performed.

## 2. Identifier principles

1. An identifier must have one semantic type and one stable meaning.
2. Identifier namespaces must distinguish API endpoints from test cases, even when both concern the same domain.
3. IDs are immutable once referenced by a released specification, test result, audit record or implementation evidence.
4. Renaming creates an alias/mapping; it does not erase historical references.
5. Never infer that a missing sequence number is available until the full repository and design inventory is checked.
6. A proposed ID is not an accepted or implemented feature.
7. IDs do not grant permissions or imply approval.
8. Hashes, version strings, file paths and provider/model names are not business identifiers.

## 3. Canonical namespace proposal

| Entity type | Canonical format | Example | Owner |
|---|---|---|---|
| Requirement | `REQ-<DOMAIN>-NNN` | `REQ-GOV-001` | Requirement / Architecture Registry |
| Architecture Decision | `ADR-NNN` | `ADR-181` | ADR Registry |
| Module | `MOD-NNN` | `MOD-003` | Master Specification Registry |
| API endpoint | `API-<DOMAIN>-NNN` | `API-GOV-001` | API / Contract Registry |
| Data entity or data requirement | `DATA-<DOMAIN>-NNN` | `DATA-GOV-001` | Data Model Registry |
| Contract | `CTR-<DOMAIN>-NNN` | `CTR-API-001` | Contract Registry |
| Security control | `SEC-<DOMAIN>-NNN` | `SEC-EXEC-001` | Security Control Registry |
| Test case | `TEST-<DOMAIN>-NNN` | `TEST-GOV-001` | Quality Management |
| Implementation evidence | `IMPL-<DOMAIN>-NNN` | `IMPL-GOV-001` | Implementation Registry |
| Release record | `REL-NNN` | `REL-001` | Release / Quality Management |
| Change request | `CR-NNN` | `CR-001` | Change Management |
| Finding | `FIND-NNN` | `FIND-001` | Review / Audit Registry |

`<DOMAIN>` is a controlled uppercase token, not a free-form title. Domain tokens must be registered before use. The same numeric suffix may exist in different entity namespaces; the full prefixed identifier remains unique.

## 4. Repository inventory evidence

The initial inventory below is historical. The authoritative repository-wide inventory snapshot is the follow-up in §12, taken from all tracked files at baseline commit `cd8f5ac1c6519866c33bf7e69685d4c99719ff89`.

### 4.1 Files present in the inspected branch

- `docs/architecture.md`
- `docs/security-and-release.md`
- `docs/test-matrix.md`
- `config/models.yaml`
- `config/budgets.yaml`
- `config/policy.yaml`
- `config/env.example`
- Three registry documents added in the preceding commit.

No standalone API Registry or Data Model Registry file was found at the proposed `docs/registry/` paths in this branch at the time of inspection. Their previous chat drafts are not repository artifacts.

### 4.2 Test identifiers observed in `docs/test-matrix.md`

The current test matrix uses legacy test IDs without a dedicated `TEST-` namespace. The following IDs were observed in the file:

| Legacy prefix | Observed identifiers | Proposed canonical test namespace |
|---|---|---|
| API | API-001–014 | TEST-API-001–014 |
| BUD | BUD-001–031 | TEST-BUD-001–031 |
| CFG | CFG-001–014 | TEST-CFG-001–014 |
| DB | DB-001–015 | TEST-DB-001–015 |
| DOC | DOC-001–018 | TEST-DOC-001–018 |
| EGR | EGR-001–007 | TEST-EGR-001–007 |
| GIT | GIT-001–011 | TEST-GIT-001–011 |
| MAP | MAP-001–016 | TEST-MAP-001–016 |
| MOCK | MOCK-001–010 | TEST-MOCK-001–010 |
| PRV | PRV-001–022 | TEST-PRV-001–022 |
| REL | REL-001–020 | TEST-REL-001–020 |
| RUN | RUN-001–010 | TEST-RUN-001–010 |
| WIN | WIN-001–020 | TEST-WIN-001–020 |

These are observed ranges in the current test matrix; they do not assert that every ID in every range is present unless the source file confirms it. The listed ranges above were extracted from the actual identifiers in that file.

### 4.3 Important namespace collision

The current test matrix contains `API-001` through `API-014` as test-case identifiers. Other design material proposes API endpoint identifiers such as `API-WF-001`, `API-GOV-001` and `API-BUD-001`.

The legacy test IDs must therefore not be interpreted as endpoint IDs. The proposed mapping is:

- Legacy test `API-001` → proposed test ID `TEST-API-001`
- Legacy test `API-014` → proposed test ID `TEST-API-014`
- Endpoint IDs remain in the `API-<DOMAIN>-NNN` namespace.

The mapping is proposed only. Existing source references must be updated atomically in a future approved migration, with aliases retained for historical reports.

### 4.4 Other design identifiers not yet inventoried

Prior design discussions mention identifiers such as `WF-016`, `MEM-016`, `GOV-023`, `GOV-024`, `OBS-021`, `INT-001` and `BUS-001` onward. Their full source inventory and exact semantics have not yet been verified against repository files.

Treat these as conversation-derived candidate identifiers, not repository-confirmed canonical records.

## 5. Legacy mapping policy

A mapping record must include:

- `legacy_id`
- `canonical_id`
- `entity_type`
- `source_file` or source record
- `mapping_status`
- `reason`
- `introduced_in` and `effective_from`
- `references_updated`
- `verification_evidence`

Allowed mapping statuses:

| Status | Meaning |
|---|---|
| PROPOSED | Candidate mapping; not approved |
| APPROVED | Mapping approved for migration |
| MIGRATED | All in-scope references updated and verified |
| ALIAS_ONLY | Old identifier remains supported as a permanent historical alias |
| REJECTED | Mapping was incorrect |
| NEEDS_REVIEW | Ambiguous type or duplicate meaning |

Example:

```yaml
legacy_id: "API-001"
canonical_id: "TEST-API-001"
entity_type: "TEST_CASE"
source_file: "docs/test-matrix.md"
mapping_status: "PROPOSED"
reason: "Legacy API-prefixed test identifier conflicts semantically with API endpoint namespace."
references_updated: false
verification_evidence: []
```

## 6. Collision and ambiguity rules

Classify each issue as:

- EXACT_DUPLICATE: same full ID assigned to multiple records.
- TYPE_COLLISION: same legacy ID used for different entity types.
- SEMANTIC_DUPLICATE: different IDs describe the same record.
- ALIAS_COLLISION: alias resolves to more than one canonical record.
- GAP_UNVERIFIED: sequence gap with unknown historical usage.
- ORPHAN_REFERENCE: reference points to no registered record.
- UNREGISTERED_ID: record uses an ID outside the registry.
- AMBIGUOUS_MEANING: record type or meaning cannot be established.

Do not resolve a collision by choosing the newest-looking title or deleting one record. Compare source, scope, references, approval history and implementation evidence.

## 7. Migration procedure

1. Freeze the current identifier inventory for the target branch and commit.
2. Scan every tracked Markdown, YAML, JSON, source, test and workflow file.
3. Extract ID-like tokens with file and line references.
4. Classify each token by entity type and semantic owner.
5. Detect exact duplicates, type collisions, semantic duplicates and orphan references.
6. Propose mappings without modifying source files.
7. Review mappings with the owning module and required decision owner.
8. Obtain explicit approval for any normative renumbering or breaking reference change.
9. Update references in one controlled change set; preserve historical aliases.
10. Run repository-wide link, schema, reference and test checks.
11. Publish the mapping report with commit SHA and evidence.

A mapping must not be marked MIGRATED until all in-scope references and historical compatibility requirements have been verified.

## 8. Registry ownership

| Registry | Owns |
|---|---|
| ADR Registry | ADR IDs and decision lifecycle |
| Master Specification Registry | Requirement/module index and cross-document links |
| API Registry | API endpoint IDs |
| Data Model Registry | Data entity and data requirement IDs |
| Contract Registry | Contract IDs and versions |
| Security Control Registry | Security control IDs |
| Quality Management | Test IDs, runs and evidence references |
| Implementation Registry | Implementation evidence IDs |
| Release Registry | Release records |
| Change Management | Change request IDs |

A module may propose an identifier in its domain, but the registry owner validates namespace and uniqueness before publication.

## 9. Validation requirements

Future automated validation should check:

- Canonical ID regular expressions by entity type.
- Global uniqueness of full canonical IDs.
- No API endpoint ID is registered as a test case.
- Every alias resolves to exactly one canonical record.
- Every reference resolves or is explicitly marked external/unverified.
- No canonical ID is reused after retirement.
- Every migration has a source commit, target commit and reviewable diff.
- Registry status agrees with actual repository evidence.

Suggested initial validator output states: PASS, FAIL, BLOCKED, NOT_RUN. A missing inventory or inaccessible source must produce BLOCKED/NOT_RUN, never PASS.

## 10. Current disposition and limitations

- This document establishes a proposed naming and migration policy.
- The test-matrix legacy prefix inventory is based on the inspected branch file.
- The earlier inventory was incomplete; see §12 for the all-tracked-file scan baseline. The scan does not prove global semantic uniqueness.
- Conversation-only architecture IDs have not been treated as repository-confirmed records.
- No existing identifier has been renamed by this commit.
- No API, Data Model, Security or Test source document has been modified.
- No automated validator or tests have been implemented or run.
- Global uniqueness is NOT ESTABLISHED.

## 11. Acceptance criteria

- Full tracked-file inventory is generated and versioned for the target commit.
- Every ID-like token is classified or explicitly marked unresolved.
- Every duplicate and ambiguity has an owner and disposition.
- All approved mappings preserve historical traceability.
- No identifier migration is performed without explicit scope approval.
- Automated checks report evidence and never infer success from missing data.


## 12. Repository-wide identifier inventory — 2026-12-31 baseline

### 12.1 Scope and method

The feature branch was re-read at baseline commit
`cd8f5ac1c6519866c33bf7e69685d4c99719ff89`. The recursive Git tree contained
17 tracked files. All 17 files were fetched and scanned for identifier-like
tokens matching the repository inventory pattern. The scan produced:

- 363 distinct identifier-like tokens after excluding generic placeholders
  and non-record technical labels.
- 485 total token occurrences.
- 8 files containing registered-looking or candidate identifiers.
- 9 tracked files with no matching identifier-like tokens under this scan rule.

This is a lexical inventory, not a semantic registry. It does not prove that
every token is a record, that every record has been found in conversation
history, or that the repository is collision-free. Occurrences include
definitions, references, examples, range labels and historical mentions.
The scanner did not perform AST parsing, YAML schema validation, link
resolution, semantic equivalence analysis or external-history recovery.

### 12.2 Complete tracked-file scope

The 17 files inspected were:

- `README.md`
- `config/budgets.yaml`
- `config/env.example`
- `config/models.yaml`
- `config/policy.yaml`
- `docs/architecture.md`
- `docs/registry/adr-registry.md`
- `docs/registry/end-to-end-security-verification-plan.md`
- `docs/registry/global-id-legacy-mapping-registry.md`
- `docs/registry/master-specification-registry.md`
- `docs/registry/master-traceability-index.md`
- `docs/registry/requirements-traceability-architecture.md`
- `docs/registry/security-control-traceability-matrix.md`
- `docs/registry/specification-conflict-audit.md`
- `docs/registry/specification-consistency-audit-v1.0.md`
- `docs/security-and-release.md`
- `docs/test-matrix.md`

The Git tree was not truncated. This scope means all files tracked by Git at
this commit, not untracked local files, ignored files, inaccessible external
documents, or future changes.

### 12.3 Observed identifier families

| Family | Observed forms / range | Current interpretation | Governance disposition |
|---|---|---|---|
| ADR | ADR-001 through ADR-181, with indexed gaps | Architecture decision identifiers and range references | ADR Registry owns; gaps remain UNVERIFIED, not reusable |
| CDR | CDR-001–008 | Conversation-backed confirmed decision records | Keep distinct from numbered ADRs until explicit mapping is approved |
| REV | REV-001 | Review / review-scope identifier | Existing reference; reserve family, do not infer a global review registry |
| E2E | E2E-S01–S26 | End-to-end verification scenarios | Plan-scoped scenario IDs; do not silently treat as globally registered TEST IDs |
| API | API-001–014, API-021, API-BUD-001, API-GOV-001, API-WF-001 | Legacy API-prefixed test IDs plus proposed domain API endpoint IDs | TYPE_COLLISION risk; see §12.4 |
| BUD | BUD-001–031 | Legacy test-case IDs in test matrix | Test namespace only in current source |
| CFG | CFG-001–014 | Legacy test-case IDs in test matrix | Test namespace only in current source |
| DB | DB-001–015 | Legacy test-case IDs in test matrix | Test namespace only in current source |
| DOC | DOC-001–018 | Legacy test-case IDs in test matrix | Test namespace only in current source |
| EGR | EGR-001–007 | Legacy test-case IDs in test matrix | Test namespace only in current source |
| GIT | GIT-001–011 | Legacy test-case IDs in test matrix | Test namespace only in current source |
| MAP | MAP-001–016 | Legacy test-case IDs in test matrix | Test namespace only in current source |
| MOCK | MOCK-001–010 | Legacy test-case IDs in test matrix | Test namespace only in current source |
| PRV | PRV-001–022 | Legacy test-case IDs in test matrix | Test namespace only in current source |
| REL | REL-001–020 | Legacy release-prefixed test IDs in test matrix | TYPE_COLLISION risk with proposed REL release-record namespace |
| RUN | RUN-001–010 | Legacy test-case IDs in test matrix | Test namespace only in current source |
| WIN | WIN-001–020 | Legacy test-case IDs in test matrix | Test namespace only in current source |
| WF | WF-016; WF-COMP-S01–S15 | Workflow design reference and task-completion local scenarios | Keep local scope; no formal global test migration yet |
| MEM | MEM-016 | Memory design reference | Candidate architecture ID; owner/record recovery needed |
| GOV | GOV-023–024 | Governance design references | Candidate architecture IDs; owner/record recovery needed |
| OBS | OBS-021 | Observability design reference | Candidate architecture ID; owner/record recovery needed |
| INT | INT-001 | Integration design reference | Candidate architecture ID; owner/record recovery needed |
| BUS | BUS-001 | Business discovery design reference | Candidate architecture ID; owner/record recovery needed |
| REQ | REQ-GOV-001 | Requirement-style identifier | Proposed canonical namespace; record status needs registry confirmation |
| MOD | MOD-003 | Module-style identifier | Proposed canonical namespace; record status needs registry confirmation |
| DATA | DATA-GOV-001 | Data entity / requirement-style identifier | Proposed canonical namespace; record status needs registry confirmation |
| CTR | CTR-API-001 | Contract-style identifier | Proposed canonical namespace; record status needs registry confirmation |
| SEC | SEC-* domain-prefixed controls | Security control identifiers in security matrix | Security Control Registry owner; proposed IDs remain draft unless registered |
| TEST | TEST-* examples and proposed mappings | Canonical test-ID proposal, including examples | No bulk migration approved or executed |
| IMPL | IMPL-GOV-001 | Implementation evidence example | Proposed namespace; no evidence record implied |
| CR | CR-001 and CR-NNN | Change request example / placeholder | Proposed namespace; no live change record implied |
| FIND | FIND-001 and FIND-NNN | Finding example / placeholder | Proposed namespace; no live finding record implied |
| SCA | SCA-001–018 | Specification-conflict audit findings | Audit-local finding IDs; formal global registration pending |
| AUD | AUD-001–007 | Specification-consistency audit findings | Audit-local finding IDs; formal global registration pending |

The table reports the families found by the scan and their current document
context. It does not assert that every intermediate number in a displayed
range is a separately recoverable record.

### 12.4 Confirmed ambiguity and collision dispositions

| Issue | Classification | Evidence / interpretation | Disposition |
|---|---|---|---|
| API-001–014 | TYPE_COLLISION risk | These are test cases in `docs/test-matrix.md`; API endpoint IDs use domain-prefixed forms such as API-GOV-001 | Keep current source references unchanged; proposed mapping to TEST-API-001–014 remains PROPOSED |
| REL-001–020 | TYPE_COLLISION risk | These are test cases in `docs/test-matrix.md`; §3 proposes REL-NNN for release records | Reserve REL-NNN for release records; proposed test mapping to TEST-REL-001–020 remains PROPOSED |
| ADR indexed ranges | GAP_UNVERIFIED | ADR Registry lists broad ranges and explicitly says individual records are not recovered for some ranges | Do not allocate gaps; recover source ADRs and approval evidence first |
| CDR-001–008 vs ADR IDs | AMBIGUOUS_MAPPING | CDRs are conversation-backed decisions, but original ADR mapping is not established | Keep CDR IDs as distinct decision references until individually reconciled |
| E2E-S01–S26 and WF-COMP-S01–S15 | NAMESPACE_SCOPE_AMBIGUITY | Scenario IDs are scoped to their respective plans/matrices | Retain as local scenario identifiers; do not claim they satisfy canonical TEST registry requirements |
| SCA-001–018 and AUD-001–007 | REGISTRY_OWNERSHIP_GAP | Audit findings have IDs but global namespace ownership and lifecycle integration are not fully defined | Keep current references; register audit finding families and ownership before new allocation |
| WF-016, MEM-016, GOV-023–024, OBS-021, INT-001, BUS-001 | SOURCE_RECOVERY_GAP | These appear in design references, but a complete authoritative record and owner mapping is not established by the repository scan | Treat as candidate references, not permission to allocate adjacent numbers |

No EXACT_DUPLICATE record assignment was confirmed solely from repeated
cross-document occurrences. Repeated mentions are expected references and
must not be counted as duplicate definitions without record-level analysis.
Semantic duplicates and orphan references remain NOT ASSESSED.

### 12.5 Canonical namespace governance proposal

The following rules are recommended for future records. They do not migrate
or rename existing IDs:

1. **Canonical entity IDs must be type-prefixed.** Test cases use
   `TEST-<DOMAIN>-NNN`; API endpoints use `API-<DOMAIN>-NNN`;
   release records use `REL-NNN`.
2. **Legacy test prefixes are source-contextual.** Existing BUD/CFG/DB/DOC/
   EGR/GIT/MAP/MOCK/PRV/RUN/WIN IDs remain recognizable as legacy test IDs
   in the test matrix until an approved migration is executed.
3. **API and REL ambiguity must not spread.** Do not create new unqualified
   API-NNN test IDs or REL-NNN test IDs. New tests require TEST-* IDs after
   reservation by Quality Management.
4. **Plan-local scenario IDs remain local.** E2E-SNN and WF-COMP-SNN may be
   referenced as scenario keys within their owning plans, but must not be
   presented as globally registered TEST IDs without an explicit registry
   entry and mapping.
5. **Decision records remain separate from decision references.** ADR and
   CDR are distinct until each CDR is mapped to an exact ADR record through
   a reviewed, evidence-backed decision.
6. **Audit finding namespaces need owners.** SCA and AUD remain existing
   audit-local IDs; future global allocation requires an explicit owner,
   lifecycle, and cross-audit uniqueness rule.
7. **No inferred reuse.** Missing, retired, rejected, or unverified sequence
   numbers are never assumed reusable.
8. **Definition and reference must be distinguishable.** Registries own
   definitions; other documents cite IDs. Repetition in a reference does
   not create another record.
9. **Allocation is serialized.** A registry owner reserves an ID against
   the current branch baseline before a record is published. Concurrent
   proposals must not allocate the same ID.
10. **Migration is additive and reversible.** Each approved mapping retains
    the old ID as an alias where historical evidence may refer to it. A
    breaking rename requires a separately approved migration plan.

### 12.6 Recommended migration sequence

| Priority | Work item | Why | Gate |
|---|---|---|---|
| P0 | Confirm TEST namespace and reserve canonical IDs | Prevent new API/REL test ambiguity | User approval of normative namespace policy |
| P1 | Build record-level manifest for every test case | Distinguish definitions from references and scenario labels | Complete test-matrix parse and owner review |
| P1 | Reconcile API-001–014 and REL-001–020 | Existing legacy test IDs conflict with proposed entity namespaces | Explicit migration approval |
| P1 | Recover ADR originals and reconcile CDR-001–008 | Avoid assigning IDs into unknown historical gaps | Source and approval evidence |
| P2 | Register SCA/AUD finding ownership and lifecycle | Make audit IDs governable across audit documents | Registry owner decision |
| P2 | Recover candidate design IDs WF/MEM/GOV/OBS/INT/BUS | Establish authoritative definitions and references | Source recovery and semantic review |
| P3 | Implement automated registry validator | Enforce syntax, uniqueness, aliases and reference resolution | Runtime/tooling scope and test plan approved |

### 12.7 Baseline status

- All 17 tracked files at commit `cd8f5ac1c6519866c33bf7e69685d4c99719ff89`
  were fetched and included in the lexical scan.
- 363 distinct identifier-like tokens and 485 occurrences were recorded by
  the stated scan rule.
- The scan is complete only for the tracked-file snapshot, not for external
  history, untracked files, future changes or semantic record identity.
- No identifier was renamed, deleted, newly allocated as canonical, or
  migrated by this update.
- Existing API- and REL-prefixed test references remain unchanged.
- No automated validator, YAML parser, reference resolver or tests were run.
- Global semantic uniqueness remains NOT ESTABLISHED.
- AUD-004 remains OPEN pending record-level classification, source recovery,
  policy approval and future validation evidence.

