# AIMC Identifier Validation Specification v0.5

> Status: DRAFT — VALIDATION DESIGN; APPROVED NAMESPACE POLICY BINDING  
> Source snapshot reviewed: `d1fc3902b09f9ea6daa210235861552ba8fb723d`  
> Namespace policy: APPROVED — `docs/registry/namespace-policy.yaml` v1.0.0  
> Existing identifiers: UNCHANGED  
> Validator implementation: IMPLEMENTED IN FEATURE BRANCH — NOT EXECUTED  
> Fixtures/tests: CODE WRITTEN, NOT EXECUTED  
> Independent review: NOT COMPLETED

## 1. Purpose

Define a deterministic, fail-closed validation contract for AIMC identifiers, canonical records, aliases, references, ranges and namespace ownership. This document is a design specification for a future validator; it is not authorization to migrate identifiers or to treat proposed namespaces as approved.

The validator must distinguish record definitions from references, examples, range declarations, historical mentions and plan-local scenario labels. A lexical token count is not a canonical-record count and is not proof of uniqueness.

## 2. Scope and non-goals

In scope:
- canonical record identity and ownership metadata;
- syntax validation by declared identifier type;
- duplicate canonical-key detection;
- reference resolution and explicit unresolved classifications;
- range-claim validation without inventing missing records;
- namespace/type separation for API and REL families;
- ownership/lifecycle distinction for AUD and SCA;
- plan-local E2E/WF scenario scope;
- legacy aliases and controlled migration metadata;
- deterministic output, blocking rules and test fixtures.

Out of scope:
- approving the proposed namespace catalogue;
- allocating new production IDs;
- renaming, deleting, retiring or migrating existing IDs;
- recovering inaccessible historical records;
- deciding whether any CDR is an ADR;
- implementing a parser, repository scanner or CI gate;
- asserting that repository-wide uniqueness currently holds.

## 3. Normative status and configuration boundary

The namespace catalogue, allowed identifier forms, ownership boundaries, lifecycle vocabulary, legacy-ID treatment and plan-local scope rules are approved in `docs/registry/namespace-policy.yaml` v1.0.0. Other validation-contract details in this document remain design requirements and are not evidence of implementation.

A validator must load the explicitly approved, versioned manifest. It must not infer policy from this draft, examples, directory names, commit recency or model output. If the manifest is absent, invalid, ambiguous or unapproved, the result is BLOCKED and no global PASS may be emitted. A future policy change requires a new approved manifest version and corresponding compatibility review.

## 4. Canonical record model

A canonical record is a single authoritative definition, not every occurrence of an identifier-shaped token.

Proposed minimum record fields:

| Field | Requirement | Meaning |
|---|---|---|
| id | Required | Full identifier string |
| entity_type | Required | One approved semantic type |
| owner_registry | Required | Stable registry key responsible for this record |
| record_key | Required | Stable source key, normally repository-relative path plus structured record key |
| status | Required | Approved lifecycle value |
| source | Required | Repository path and source revision or equivalent immutable provenance |
| scope | Required where applicable | Product, module, plan or historical scope |
| aliases | Optional | Explicit legacy aliases resolving to this record |
| references | Optional | Outgoing identifier references, each typed |
| approval | Required for accepted normative records | Approval evidence and scope, or explicit NOT_APPLICABLE reason |
| supersedes / superseded_by | Optional | Explicit lifecycle links |

The canonical uniqueness key is proposed as `(entity_type, id)`. A separate global-string uniqueness check must also be performed unless the approved policy explicitly permits cross-type reuse. The same `record_key` must not silently define multiple canonical records of the same type. Multiple representations or summary tables must declare their source/derived-view relationship rather than count as separate allocations.

A path, line number, occurrence, example, range endpoint or reference is not by itself a canonical record key.

## 5. Proposed syntax catalogue

The following patterns are illustrative proposals, not approved allocations:

| Type | Proposed pattern | Notes |
|---|---|---|
| ADR | `^ADR-[0-9]{3}$` | Numbered decision record |
| CDR | `^CDR-[0-9]{3}$` | Conversation-backed decision reference; separate from ADR pending reconciliation |
| API_ENDPOINT | `^API-[A-Z][A-Z0-9]*-[0-9]{3}$` | Domain-qualified endpoint |
| TEST_CASE | `^TEST-[A-Z][A-Z0-9]*-[0-9]{3}$` | Proposed canonical test case |
| LEGACY_TEST | Source-specific legacy form | Preserve current IDs until migration is approved |
| RELEASE_RECORD | To be approved | Must not collide with legacy REL test IDs |
| SEC_CONTROL | `^SEC-[A-Z][A-Z0-9]*-[0-9]{3}$` | Security control |
| REQ | `^REQ-[A-Z][A-Z0-9]*-[0-9]{3}$` | Requirement |
| MOD | `^MOD-[0-9]{3}$` | Module |
| DATA | `^DATA-[A-Z][A-Z0-9]*-[0-9]{3}$` | Data entity/requirement |
| CTR | `^CTR-[A-Z][A-Z0-9]*-[0-9]{3}$` | Contract |
| IMPL | `^IMPL-[A-Z][A-Z0-9]*-[0-9]{3}$` | Implementation evidence |
| CR | `^CR-[0-9]{3}$` | Change request |
| FIND | `^FIND-[0-9]{3}$` | General finding, only if ownership is approved |
| AUD | `^AUD-[0-9]{3}$` | Consistency-audit-local finding family unless globalized |
| SCA | `^SCA-[0-9]{3}$` | Specification-conflict-audit-local finding family unless globalized |
| E2E local | `^E2E-S[0-9]{2}$` | Plan-local scenario key |
| WF-COMP local | `^WF-COMP-S[0-9]{2}$` | Workflow-completion local scenario key |

The validator must use a type-to-pattern table from the approved manifest, not guess the type from a prefix alone. Legacy forms are validated against source-specific compatibility declarations and must not be silently reinterpreted as new canonical types.

## 6. Record and occurrence classification

Each identifier-shaped occurrence must be classified as exactly one of:
- CANONICAL_DEFINITION
- REFERENCE
- ALIAS_DEFINITION
- RANGE_DECLARATION
- EXAMPLE_OR_PLACEHOLDER
- HISTORICAL_MENTION
- PLAN_LOCAL_SCENARIO
- EXTERNAL_REFERENCE
- UNCLASSIFIED

An UNCLASSIFIED occurrence blocks a global PASS. A reference may point to a canonical record, an approved alias, an explicitly external record, or a declared historical/unresolved target. An example or placeholder must never be counted as a canonical allocation.

Derived summaries (for example, a mapping table that repeats a CDR from a primary register) must include a source-record pointer. The validator should report repeated representations separately from duplicate canonical definitions.

## 7. Duplicate and ownership checks

The validator must detect at least:
1. duplicate `(entity_type, id)` assigned to different canonical record keys;
2. duplicate global ID strings across incompatible types;
3. one record key assigned multiple canonical IDs of the same type without an explicit version/alias rule;
4. one alias resolving to zero or multiple canonical records;
5. owner registry mismatch or missing owner;
6. conflicting lifecycle status between primary record and derived views;
7. two records claiming mutually inconsistent supersession relationships.

Repeated references are not duplicate definitions. A duplicate is confirmed only when two distinct canonical definitions claim the same uniqueness key. If the scanner cannot distinguish definition from reference, classify as UNCLASSIFIED and block global PASS rather than report a false duplicate or silently ignore it.

## 8. Reference resolution

Each reference must declare or inherit an expected entity type. Resolution order:
1. exact canonical ID and expected type;
2. exact alias and expected type;
3. explicitly registered external reference;
4. explicitly historical or unresolved reference with reason and owner.

Outcomes:
- RESOLVED
- RESOLVED_ALIAS
- EXTERNAL_DECLARED
- HISTORICAL_DECLARED
- UNRESOLVED
- AMBIGUOUS
- TYPE_MISMATCH

UNRESOLVED, AMBIGUOUS and TYPE_MISMATCH block global PASS unless the approved policy defines a narrowly scoped, time-bounded exception. An exception must have an owner, reason, scope, expiry/review date and audit record. No model output or scanner heuristic may create an exception.

## 9. Range validation

A range declaration (for example, ADR-001–012) is metadata about an asserted interval, not proof that each identifier in that interval exists.

The validator must:
- preserve the literal range and its source;
- check range syntax and start/end ordering;
- expand expected members only for comparison, never create records;
- compare each member against independently recovered canonical definitions;
- report PRESENT, MISSING_UNVERIFIED, EXPLICITLY_WITHHELD or CONFLICTING;
- never classify a missing number as available for allocation;
- never infer a title, status, approval or record body from a range topic label.

A range containing unrecovered entries is INCOMPLETE and cannot support a global uniqueness PASS. Existing ADR-013–027, ADR-151–170 and ADR-181 discrepancy remain unresolved until source evidence is recovered.

## 10. Explicit collision and scope rules

### 10.1 API

Current repository evidence classifies API-001–014 as legacy test-case IDs. Proposed API endpoint identifiers use domain-qualified forms such as API-GOV-001. The validator must not reinterpret API-001–014 as endpoints. A future alias or migration to TEST-API-NNN requires explicit approval, source-reference inventory and compatibility evidence.

### 10.2 REL

Current repository evidence classifies REL-001–020 as legacy test-case IDs. A proposed REL-NNN release-record namespace would collide with this visible family. The validator must block creation of a release record using an ambiguous REL-NNN form until a distinct release namespace is approved. Existing test IDs remain unchanged.

### 10.3 AUD and SCA

AUD-001–007 and SCA-001–018 are separate finding families currently owned by separate audit documents. They must remain distinguishable by owner registry and record key. A general FIND namespace must not absorb or alias them automatically. Globalization requires an explicit ownership and lifecycle decision.

### 10.4 E2E and WF

E2E-S01–S26 and WF-COMP-S01–S15 are plan-local scenario keys. They are not automatically canonical TEST records. A future mapping must retain the local key, target canonical ID, plan owner, source revision and migration status. Until then, validate them only within their declared plan scope.

### 10.5 CDR and ADR

CDR-001–008 remain distinct from numbered ADRs. The validator must not map them by thematic similarity or numeric proximity. A mapping requires source text and approval provenance.

## 11. Legacy alias and migration model

Proposed alias record:

```yaml
alias_id: "API-001"
canonical_id: "TEST-API-001"
entity_type: "TEST_CASE"
source_record: "docs/test-matrix.md#API-001"
status: "PROPOSED"
approved_by: null
approval_reference: null
effective_from: null
references_updated: false
verification_evidence: []
```

This is an illustrative fixture only; it does not authorize the mapping.

Allowed migration lifecycle:
- PROPOSED
- APPROVED
- IN_PROGRESS
- MIGRATED
- ALIAS_ONLY
- REJECTED
- NEEDS_REVIEW
- BLOCKED

A mapping cannot become MIGRATED until every in-scope definition and reference is updated or intentionally retained as a documented alias, historical evidence is preserved, and before/after repository checks pass. No alias may resolve to multiple canonical records.

## 12. Deterministic validator contract

Input:
- immutable repository commit/tree;
- approved, versioned namespace-policy manifest;
- record and alias registries;
- explicitly declared scan scope and exclusions.

Output must include:
- validator version and policy-manifest version/hash;
- repository commit and complete tree identity;
- files scanned, excluded and inaccessible;
- every canonical definition and owner;
- every classified occurrence with source location;
- syntax, duplicate, ownership, range and reference findings;
- aliases and migration state;
- unresolved exceptions and expiry;
- summary status and machine-readable exit code.

Required top-level statuses:
- PASS: complete declared scope scanned; approved policy loaded; all blocking checks passed; no unclassified or inaccessible in-scope content.
- FAIL: one or more deterministic validation violations found.
- BLOCKED: policy missing/unapproved, scope incomplete, inaccessible files, unresolved ownership or other prerequisite absent.
- NOT_RUN: validator was not executed.

PASS is prohibited when any in-scope file is missing, parsing fails, identifier occurrence is unclassified, canonical owner is unknown, a required reference is unresolved, a range is incomplete, or the policy manifest is unapproved. Warnings may coexist with PASS only if the approved policy explicitly defines them as non-blocking and the report lists them.

The validator must be deterministic: same commit, policy manifest, configuration and validator version produce byte-equivalent normalized findings, excluding explicitly documented runtime metadata.

## 13. Proposed fixture catalogue (NOT RUN)

Positive fixtures:
- V-P01: one valid canonical record with approved owner and syntax → PASS for isolated fixture.
- V-P02: reference resolves to exactly one canonical record → RESOLVED.
- V-P03: one alias resolves to exactly one canonical record → RESOLVED_ALIAS.
- V-P04: repeated references to one definition are not counted as duplicate definitions.
- V-P05: declared plan-local scenario validates within its plan scope without becoming a global TEST record.
- V-P06: explicitly declared external reference is reported as EXTERNAL_DECLARED.

Negative fixtures:
- V-N01: two canonical definitions claim the same type and ID → FAIL.
- V-N02: one alias resolves to two canonical records → FAIL.
- V-N03: reference target is absent and not declared historical/external → FAIL.
- V-N04: reference resolves to a record of the wrong type → FAIL.
- V-N05: owner registry is missing or conflicts with manifest → FAIL/BLOCKED.
- V-N06: unexpanded or unsupported range is treated as proof of records → FAIL.
- V-N07: missing range member is treated as an available ID → FAIL.
- V-N08: API-001 is interpreted as an API endpoint despite its legacy test ownership → FAIL.
- V-N09: REL-001 is allocated as a release record while legacy test ownership remains ambiguous → BLOCKED.
- V-N10: CDR is mapped to ADR by topic similarity only → FAIL.
- V-N11: AUD and SCA records are collapsed without approved owner mapping → FAIL.
- V-N12: inaccessible in-scope file is omitted while global PASS is emitted → BLOCKED.
- V-N13: unclassified identifier-shaped token is silently ignored → FAIL/BLOCKED.
- V-N14: unapproved policy manifest is used to emit PASS → BLOCKED.
- V-N15: alias marked MIGRATED while references remain unverified → FAIL.

These fixtures specify expected behavior only. They are not executable tests and have NOT BEEN RUN.

## 14. Implementation gates

Before validator implementation:
1. Approve namespace catalogue, owner registry and status vocabulary.
2. Resolve the API and REL namespace decisions without changing legacy records prematurely.
3. Define how AUD/SCA and plan-local E2E/WF records are governed.
4. Approve the canonical record schema and policy-manifest versioning.
5. Confirm the complete tracked-file scan scope and supported file formats.
6. Recover or explicitly classify outstanding ADR/CDR and design-reference sources.

Before declaring AUD-004 closed:
- implement deterministic scanner/parser and resolver;
- run positive and negative fixtures;
- validate the complete repository tree;
- publish immutable machine-readable evidence;
- obtain independent review;
- reconcile all findings and approved exceptions.

## 15. Current disposition

This specification is a DRAFT design artifact only. It does not approve proposed namespace formats, reserve identifiers, authorize migration, establish global uniqueness or prove runtime behavior.

Existing IDs remain unchanged. The validator is NOT IMPLEMENTED; fixtures are NOT RUN; independent review is NOT COMPLETED. AUD-004 remains PARTIALLY_RESOLVED at documentation/reconciliation level only. Release posture remains NO-GO for provider activation, paid dispatch, Runner, Release Apply, merge and production.


## 16. Approved namespace governance binding

Namespace governance was approved on 2027-01-01 and is recorded in:
- Decision record: `docs/registry/namespace-governance-decision.md` v1.0.
- Normative policy manifest: `docs/registry/namespace-policy.yaml` v1.0.0.

The approved decisions are:
- API endpoints use `API-<DOMAIN>-NNN`; `API-001–014` remain legacy test IDs.
- Future canonical tests use `TEST-<DOMAIN>-NNN`; existing legacy test IDs remain unchanged pending a separately approved migration.
- Future release records use `RLS-NNN`; `REL-001–020` remain legacy test IDs.
- AUD and SCA remain separate owner-scoped finding families.
- E2E-SNN and WF-COMP-SNN remain plan-local scenario keys.
- CDR remains distinct from ADR; CDR-001–008 remain unmapped absent source evidence.
- Each canonical record has one authoritative owner; derived views link to the source.
- Record lifecycle, approval and migration states are separate dimensions.
- Canonical identifiers are globally unique; plan-local keys are unique within their declared plan scope.
- No existing identifiers are allocated, renamed, retired or migrated by this approval.

This approval settles namespace policy only. The validator design remains unimplemented; fixture expectations remain unexecuted; global uniqueness is not established. The illustrative alias examples in this document are not an alias registry and do not authorize mappings.


## 17. First implementation binding

A first standalone implementation is now present in the feature branch:
- `tools/identifier_inventory_scanner.py` enumerates identifier-shaped occurrences in Git-tracked text files. It marks every match UNCLASSIFIED and never infers a canonical definition.
- `tools/identifier_validator.py` validates a structured record registry against this approved manifest, including global ID uniqueness, record ownership, legacy test ranges, references, plan-local scope, approval evidence, occurrence-level classification, source paths and repository commit binding.
- `docs/registry/identifier-records.template.yaml` defines the reviewed registry input shape.
- `tests/test_identifier_inventory_scanner.py` and `tests/test_identifier_validator.py` contain unit tests.
- `requirements-validator.txt` declares the PyYAML runtime dependency.
- `docs/registry/identifier-validator-implementation.md` documents operation, constraints and known limitations.

The implementation is deliberately fail-closed:
- Missing structured registry or incomplete inventory => BLOCKED.
- Any unclassified occurrence or occurrence-ledger coverage mismatch => BLOCKED.
- Canonical allocation without explicit APPROVED state, approval reference and scope => BLOCKED.
- Domain-qualified identifiers remain blocked until a policy-owned domain catalogue is approved; the record registry cannot self-approve domains.
- Alias resolution remains disabled pending separate migration policy approval.
- E2E/WF local keys cannot be declared as canonical records.
- Existing legacy test IDs are checked against audited ranges and remain sourced from `docs/test-matrix.md`.

This is a structured-registry validator and discovery scanner, not yet a fully automated semantic classifier. The occurrence ledger requires human review. The current repository has no populated authoritative identifier-record registry, so it cannot receive a global PASS.

No local test command has been executed in this session. Tests are written but NOT EXECUTED; no CI workflow or runtime AIMC integration was added. Global uniqueness remains NOT ESTABLISHED and AUD-004 remains PARTIALLY_RESOLVED.


## 18. Canonical allocation lifecycle handling

The implementation accepts a canonical record only when its lifecycle state demonstrates an accepted allocation history: `ACCEPTED`, `DEPRECATED`, `RETIRED` or `HISTORICAL`. Each such record must retain original `APPROVED` allocation evidence, including approval reference and scope.

`DRAFT`, `PROPOSED` and `UNRESOLVED` canonical entries do not count as allocated canonical records and block global PASS if presented as canonical definitions. Legacy test records retain their separate compatibility handling. This distinction preserves historical canonical IDs without treating an unapproved proposal as an allocation.


## 19. Exact occurrence evidence and clean-tree validation

The validator now requires a clean tracked working tree before CLI validation. It pins the checked-out Git HEAD, runs the discovery scanner against that repository state, and compares the complete multiset of `(token, source_path, line, column)` keys against the reviewed occurrence ledger. Matching only the total occurrence count is insufficient.

Each ledger coordinate is also checked against the source file content. Missing, duplicated, extra, altered or incorrectly positioned occurrence entries block or fail validation. This strengthens evidence that the ledger accounts for the scanner output; it does not replace human semantic review of each classification.

The canonical namespace lookup uses the namespace key (for example, `API`) and validates the corresponding entity type separately (for example, `API_ENDPOINT`). This avoids confusing a namespace with its entity type.

No test execution or global uniqueness proof is implied by this specification update.
