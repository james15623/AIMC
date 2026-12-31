# AIMC Global ID & Legacy Mapping Registry v0.1

> Status: DRAFT  
> Repository inspection: PARTIAL (branch tree and selected specification files inspected)  
> Identifier migration: NOT EXECUTED  
> Collision-free status: NOT ESTABLISHED  
> Tests: NOT EXECUTED  
> Baseline commit: `4493c4fbc3a41666ef958ac45aee67bd34ec95eb`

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

The following inventory was extracted from the current feature-branch tree and selected files at baseline commit `4493c4fbc3a41666ef958ac45aee67bd34ec95eb`.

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
- The entire repository has not yet been scanned for all ID-like tokens.
- Conversation-only architecture IDs have not been treated as repository-confirmed records.
- No existing identifier has been renamed by this commit.
- No API, Data Model, Security or Test source document has been modified.
- No automated validator or tests have been implemented or run.
- Global uniqueness is NOT ESTABLISHED.

## 11. Acceptance criteria

- Full tracked-file inventory is generated for the target commit.
- Every ID-like token is classified or explicitly marked unresolved.
- Every duplicate and ambiguity has an owner and disposition.
- All approved mappings preserve historical traceability.
- No identifier migration is performed without explicit scope approval.
- Automated checks report evidence and never infer success from missing data.
