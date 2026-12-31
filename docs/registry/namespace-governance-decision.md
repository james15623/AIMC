# AIMC Namespace Governance Decision v1.0 — APPROVED

> Status: APPROVED — NORMATIVE GOVERNANCE DECISION  
> Repository: `james15623/AIMC`  
> Branch: `docs/aimc-v1.2.2-role-sync`  
> Source snapshot: `39b358675e29c531934baefb5980aa06053c125f`  
> Related specification: `docs/registry/identifier-validation-specification.md` v0.1  
> Existing identifiers: UNCHANGED  
> Namespace policy manifest: APPROVED — `docs/registry/namespace-policy.yaml` v1.0.0  
> Validator: NOT IMPLEMENTED — policy approval does not authorize implementation

## 1. Purpose

This decision records the approved namespace governance rules for AIMC. The normative machine-readable policy is `docs/registry/namespace-policy.yaml` v1.0.0. This document provides rationale, compatibility boundaries and the human-readable decision record.

This approval does not allocate, reserve, rename, retire or migrate identifiers; does not implement or activate a validator; and does not authorize PR creation, merge, release, provider activation, paid dispatch, Runner or production actions.

## 2. Decision principles

1. One identifier must have one authoritative semantic type and one canonical record owner.
2. A prefix must not be reused for incompatible entity types.
3. Existing identifiers retain their current meaning until an approved migration says otherwise.
4. References, examples, range declarations and plan-local scenario keys are not canonical record allocations.
5. Namespace syntax, ownership, lifecycle status and user approval are separate dimensions.
6. No missing or unverified identifier is available for reuse.
7. Migration must preserve old references, provenance and an auditable compatibility path.
8. Validator policy must be explicit, versioned and approved; code must not infer policy from draft documents.

## 3. Recommended namespace catalogue (PROPOSED)

| Semantic type | Proposed canonical form | Ownership recommendation | Current disposition |
|---|---|---|---|
| Architecture decision | `ADR-NNN` | ADR Registry | Existing range/source gaps remain unresolved |
| Conversation-backed decision | `CDR-NNN` | ADR Registry, separate CDR section | Keep separate from ADR pending source/approval reconciliation |
| API endpoint | `API-<DOMAIN>-NNN` | Future Interface / API Registry | Domain-qualified form only; no new short API-NNN endpoint IDs |
| Test case | `TEST-<DOMAIN>-NNN` | Future Test Registry | Canonical target proposal; legacy IDs unchanged |
| Release record | `RLS-NNN` | Future Release / Quality Registry | Candidate replacement for ambiguous REL-NNN release form; requires explicit approval |
| Security control | `SEC-<DOMAIN>-NNN` | Security Control Traceability Matrix / future Security Registry | Existing controls remain unchanged |
| Requirement | `REQ-<DOMAIN>-NNN` | Future Requirements Registry | Proposed |
| Module | `MOD-NNN` | Future Module Registry | Proposed |
| Data entity / data requirement | `DATA-<DOMAIN>-NNN` | Future Data Registry | Proposed |
| Contract | `CTR-<DOMAIN>-NNN` | Future Contract Registry | Proposed |
| Implementation evidence | `IMPL-<DOMAIN>-NNN` | Owning module registry or implementation evidence registry | Proposed |
| Change request | `CR-NNN` | Future Change Registry | Proposed |
| Audit finding | `AUD-NNN` | Specification Consistency Audit | Keep audit-local unless a future approved global finding registry is established |
| Specification conflict finding | `SCA-NNN` | Specification Conflict Audit | Keep audit-local and distinct from AUD |
| General finding | No allocation proposed | No owner approved | Do not introduce FIND-NNN until ownership and relationship to AUD/SCA are decided |

`NNN` means a zero-padded three-digit sequence within the approved entity type. `<DOMAIN>` is a registered uppercase domain token, not arbitrary free text. These forms are recommendations only; none is approved by this proposal.

### 3.1 API namespace decision

**Recommendation:** reserve `API-<DOMAIN>-NNN` for API endpoints/contracts only. Treat current `API-001–014` as legacy test-case IDs because that is how the current Test Matrix classifies them. Do not reinterpret or allocate new short `API-NNN` endpoint IDs.

Alternative rejected for recommendation purposes: allowing both `API-NNN` tests and `API-NNN` endpoints with contextual disambiguation. This creates avoidable ambiguity for references, automation and audit.

Any future migration of legacy API tests to `TEST-API-NNN` must be separately approved and mapped one-to-one. The example mapping in prior draft material is illustrative, not an approved alias.

### 3.2 REL namespace decision

**Recommendation:** preserve `REL-001–020` as legacy test-case identifiers. Do not allocate release records in `REL-NNN`. Adopt `RLS-NNN` as the preferred candidate release-record namespace, subject to explicit approval and a repository-wide collision/source check.

Alternative: keep `REL-NNN` for releases and migrate legacy REL tests to `TEST-REL-NNN`. This has a higher compatibility cost and risks implying an approved migration before every reference and source record is reconciled. It is not recommended at this stage.

No current REL identifier is changed by this recommendation.

### 3.3 AUD and SCA ownership

**Recommendation:** retain `AUD-NNN` under the Specification Consistency Audit and `SCA-NNN` under the Specification Conflict Audit. Their IDs are not duplicates because the prefixes and owning registers differ. Do not collapse them into `FIND-NNN` or treat the two registers as interchangeable.

If AIMC later creates a global finding registry, it must define a qualified canonical key and explicit source links; that future action must not erase original audit IDs.

### 3.4 E2E and WF scenario scope

**Recommendation:** keep `E2E-SNN` and `WF-COMP-SNN` as plan-local scenario keys. They remain useful stable references inside their owning plans but are not automatically canonical Test Registry IDs.

If promoted to canonical tests later, preserve each local key as a source alias/reference and record the target canonical TEST ID, owner plan, source revision and approval. Do not allocate TEST IDs from this draft.

### 3.5 ADR and CDR separation

**Recommendation:** retain `ADR-NNN` and `CDR-NNN` as separate types. The current CDR-001–008 remain UNMAPPED to numbered ADR records. Similar subject matter, number proximity or later commit date is insufficient mapping evidence.

If historical ADR source records remain unavailable, any future ratification of selected CDRs must be a new explicit decision and must not be represented as historical recovery.

## 4. Legacy test identifier compatibility

The current Test Matrix contains 208 scenario rows across 13 legacy families. The proposal is to retain every current visible identifier as a legacy key until a separate migration plan is approved.

| Current family | Proposed future canonical test family | Migration |
|---|---|---|
| API-NNN | TEST-API-NNN | Not approved |
| REL-NNN | TEST-REL-NNN | Not approved |
| BUD-NNN | TEST-BUD-NNN | Not approved |
| CFG-NNN | TEST-CFG-NNN | Not approved |
| DB-NNN | TEST-DB-NNN | Not approved |
| MAP-NNN | TEST-MAP-NNN | Not approved |
| WIN-NNN | TEST-WIN-NNN | Not approved |
| RUN-NNN | TEST-RUN-NNN | Not approved |
| EGR-NNN | TEST-EGR-NNN | Not approved |
| GIT-NNN | TEST-GIT-NNN | Not approved |
| DOC-NNN | TEST-DOC-NNN | Not approved |
| MOCK-NNN | TEST-MOCK-NNN | Not approved |
| PRV-NNN | TEST-PRV-NNN | Not approved |

The table is a target-shape proposal, not an alias registry or a declaration that every sequence member is recovered and canonical. References such as API-021 and other unresolved design IDs must remain UNVERIFIED until their authoritative source is found.

Migration gate for any family:
1. identify each canonical source row and owner;
2. inventory every in-scope reference and external consumer;
3. approve one-to-one old-to-new mappings;
4. define compatibility period and alias resolution;
5. update references or document intentional historical retention;
6. run complete-tree duplicate and dangling-reference checks;
7. obtain independent review;
8. record migration approval and evidence.

## 5. Canonical ownership model

Recommended single-owner registry map:

| Record family | Primary owner | Secondary/derived appearances |
|---|---|---|
| ADR / CDR | ADR Registry | Architecture and traceability references |
| API endpoint | Future Interface / API Registry | Architecture, tests and implementation docs |
| TEST | Future Test Registry | Test Matrix and verification plans |
| RLS | Future Release / Quality Registry | Release and audit evidence |
| SEC | Security Control Registry / current control matrix | E2E plan and security docs |
| REQ | Future Requirements Registry | Architecture and traceability |
| MOD | Future Module Registry | Architecture |
| DATA | Future Data Registry | Data architecture |
| CTR | Future Contract Registry | API and integration docs |
| IMPL | Owning module or implementation evidence registry | PRs, commits, test evidence |
| CR | Future Change Registry | Change-impact and approval records |
| AUD | Specification Consistency Audit | Master Traceability Index |
| SCA | Specification Conflict Audit | Master Traceability Index |
| E2E / WF local | Their owning verification/workflow plans | Traceability references only |

A secondary appearance must point to the primary record key. A derived table must not silently create a second canonical allocation.

## 6. Lifecycle vocabulary proposal

Use separate lifecycle dimensions rather than one overloaded status.

### 6.1 Record lifecycle
- DRAFT
- PROPOSED
- ACCEPTED
- DEPRECATED
- RETIRED
- HISTORICAL
- UNRESOLVED

### 6.2 Approval state
- NOT_REQUIRED_WITH_REASON
- PENDING
- APPROVED
- REJECTED
- REVOKED
- EXPIRED
- UNVERIFIED

### 6.3 Migration state
- NOT_APPLICABLE
- PROPOSED
- APPROVED
- IN_PROGRESS
- MIGRATED
- ALIAS_ONLY
- REJECTED
- NEEDS_REVIEW
- BLOCKED

A record is not ACCEPTED merely because it exists in Git. A migration is not MIGRATED merely because a mapping example exists. Review PASS, test PASS, commit success and model consensus do not substitute for required user/project approval.

## 7. Global uniqueness and scoped identifiers

**Recommendation:** canonical IDs must be unique across all canonical record types in the repository-wide approved namespace catalogue. Plan-local keys may retain their own syntax only when their owner and scope are explicit and they are not represented as global canonical IDs.

Validator checks should include:
- global canonical ID string uniqueness;
- typed uniqueness `(entity_type, id)`;
- one authoritative owner per canonical record;
- explicit source links for derived views;
- local-key uniqueness within each declared plan;
- no implicit conversion from local key to global ID;
- no reuse of missing, unverified, historical or retired IDs without explicit governance approval.

This proposal does not declare current repository-wide uniqueness.

## 8. Approval decisions required

The project owner must explicitly accept, reject or amend each item before this proposal can become normative:

| Decision | Recommended option | Approval status |
|---|---|---|
| NG-01 | API endpoints use API-DOMAIN-NNN; API-001–014 remain legacy tests | APPROVED |
| NG-02 | TEST-DOMAIN-NNN is future canonical test form; legacy test IDs unchanged until migration approval | APPROVED |
| NG-03 | REL-001–020 remain legacy tests; RLS-NNN is preferred candidate for release records | APPROVED |
| NG-04 | AUD and SCA remain distinct owner-scoped finding families | APPROVED |
| NG-05 | E2E and WF-COMP remain plan-local scenario keys until explicit test registration | APPROVED |
| NG-06 | CDR remains distinct from ADR; CDR-001–008 remain unmapped absent evidence | APPROVED |
| NG-07 | One canonical owner per record; derived views must link to source | APPROVED |
| NG-08 | Proposed lifecycle vocabulary and separate approval/migration states | APPROVED |
| NG-09 | Global canonical ID string uniqueness; scoped plan-local keys are separately governed | APPROVED |
| NG-10 | No ID allocation, renumbering or migration under this decision proposal | APPROVED |

No response, silence, continued work, document commit or reviewer recommendation may be interpreted as approval of these items.

## 9. Required follow-up after approval

Only after explicit approval:
1. publish a versioned namespace-policy manifest with approval provenance;
2. reconcile the earlier Global ID Registry tables and examples to the approved decision;
3. complete canonical owner and record-key inventory;
4. create a migration plan for legacy tests only if separately authorized;
5. implement the deterministic validator against the approved manifest;
6. execute positive and negative fixtures against the complete repository tree;
7. obtain independent review and update AUD-004 with evidence.

## 10. Current status and release boundary

This decision is APPROVED for NG-01–NG-10. The normative manifest is `docs/registry/namespace-policy.yaml` v1.0.0. No identifiers have been allocated, reserved, renamed, retired or migrated. The earlier Global ID Registry examples remain historical draft material except where explicitly reconciled to this approved policy.

AUD-004 remains PARTIALLY_RESOLVED at documentation/reconciliation level. Validator NOT IMPLEMENTED; fixtures NOT EXECUTED; repository-wide uniqueness NOT ESTABLISHED; independent review NOT COMPLETED. No PR, merge, release, provider activation, paid dispatch, Runner or production action is authorized by this decision.

## 11. Approval record

- Decision set: NG-01 through NG-10.
- Decision: APPROVED AS PROPOSED, without amendments.
- Approval evidence: user confirmation in the ChatGPT conversation on 2027-01-01, in direct response to the explicit request to approve all ten recommendations.
- Machine-readable policy: `docs/registry/namespace-policy.yaml` v1.0.0.
- Approval scope is limited to namespace governance. It does not authorize identifier allocation or migration, Validator implementation/activation, PR, merge, release, provider activation, paid dispatch, Runner or production actions.
