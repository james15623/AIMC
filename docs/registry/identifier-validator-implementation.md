# AIMC Identifier Validator Implementation v0.1

> Status: IMPLEMENTED IN FEATURE BRANCH — NOT EXECUTED / NOT INTEGRATED
> Policy source: `docs/registry/namespace-policy.yaml` v1.0.0
> Implementation: `tools/identifier_validator.py`
> Discovery scanner: `tools/identifier_inventory_scanner.py`
> Unit tests: `tests/test_identifier_validator.py` and `tests/test_identifier_inventory_scanner.py`
> Runtime dependency: `requirements-validator.txt`
> Scanner version: `0.2.0` — explicit exclusions / read-error accounting and coverage metadata
> Current unit-test inventory: 26 validator methods + 5 scanner methods = 31; WRITTEN / NOT EXECUTED
> Merge / CI / release: NOT AUTHORIZED

## 1. Purpose

Provide an independently runnable, fail-closed first implementation for AIMC namespace validation. This is a structured-registry validator, not a claim that the current repository has already been semantically inventoried or proven globally unique.

## 2. Components

| Component | Responsibility | Current boundary |
|---|---|---|
| Identifier Inventory Scanner | Enumerate identifier-shaped occurrences in tracked text files | Emits every match as UNCLASSIFIED; separates policy-defined non-text exclusions from scan errors; reports coverage metadata |
| Structured Registry | Holds reviewed canonical records, legacy records, references and plan-local keys | Template only; authoritative complete registry not yet populated |
| Policy Loader | Loads the approved versioned YAML manifest | Rejects missing, invalid or unapproved policy |
| Namespace Validator | Checks syntax, entity type, owner, lifecycle and approved domain | Domain-qualified IDs remain blocked until a policy-owned domain catalogue exists |
| Duplicate Detector | Checks duplicate global ID strings and multiple IDs per record key | Operates on explicitly classified records only |
| Reference Resolver | Resolves exact canonical IDs and checks expected entity type | Aliases are deliberately disabled |
| Scope Validator | Checks E2E/WF local-key syntax and per-plan uniqueness | Local keys are not promoted to canonical IDs |
| Evidence Gate | Requires complete inventory, matching tracked/scanned counts, source commit and classification review | Missing evidence produces BLOCKED |
| Report | Emits JSON status and diagnostics | PASS / FAIL / BLOCKED; NOT_RUN is reserved for a future orchestration layer |

## 3. Commands

From the repository root, install the isolated dependency:

```powershell
python -m pip install -r requirements-validator.txt
```

Run discovery-only scanning:

```powershell
python tools/identifier_inventory_scanner.py --root . --output artifacts/identifier-occurrences.json
```

The scanner output is discovery evidence only. Every match is UNCLASSIFIED and `inventory_complete` is always false. Unsupported file types are explicitly excluded; tracked text files that cannot be read produce scan errors and block validation. The validator refuses to assess a dirty tracked working tree, preventing a registry pinned to HEAD from being checked against uncommitted tracked content. A human reviewer must classify each occurrence as a canonical definition, reference, legacy record, plan-local key, example, range, historical mention, external reference or other explicitly supported class. Unresolved occurrences block global PASS.

Prepare the structured registry by copying `docs/registry/identifier-records.template.yaml` to `docs/registry/identifier-records.yaml`, then populate it only from reviewed evidence. Do not set `inventory_complete: true` until all tracked files are accounted for, the source commit is pinned, and classification review is complete.

Run unit tests in a controlled local checkout:

```powershell
python -m unittest discover -s tests -v
```

Run validation:

```powershell
python tools/identifier_validator.py --root . --output artifacts/identifier-validation-report.json
```

The validator requires a clean tracked working tree and fresh scanner metadata; direct registry-only validation is BLOCKED. It checks that the registry source commit matches the current Git HEAD, runs the repository scanner, and compares every reviewed occurrence-ledger key against the actual scanner output. It also binds registry file counts to scanner counts, requires tracked = scanned + explicitly excluded, and blocks on any tracked path that could not be safely read. A count-only match is insufficient. It returns exit code 0 for PASS, 1 for FAIL, and 2 for BLOCKED. A missing registry is intentionally BLOCKED.

## 4. Registry requirements

The structured registry must provide:
- `scanner_occurrence_count` equal to the number of entries in `occurrence_ledger`;
- `occurrence_ledger`: every scanner match exactly once, with token, source path, line, column and explicit classification; the validator compares the complete occurrence key multiset against a fresh scan and checks each coordinate against source content;
- `source_commit`: full lowercase Git commit SHA matching the checked-out HEAD;
- `tracked_file_count` and `scanned_file_count`: exact integer counts matching fresh scanner metadata; tracked count must equal scanned count plus explicitly excluded paths;
- `inventory_complete: true`;
- `classification_review: COMPLETE`;
- `records`: explicit canonical or legacy definitions with owner, record key, lifecycle and source path;
- `references`: explicit target ID, expected entity type and source path;
- `local_keys`: local key, owner scope and source path;
- `unclassified_occurrences`: empty list for global PASS;
- `occurrence_ledger`: every canonical definition must point to its authoritative record and source; every reference must have a matching reference record; every plan-local scenario must resolve to its declared owner scope; examples, ranges, historical and external mentions require a reason; aliases remain blocked;
- `approved_domains`: must remain empty until a versioned policy-owned domain catalogue is approved. The validator rejects self-declared domain approvals in the data registry.

Canonical records require an accepted allocation history: ACCEPTED, DEPRECATED, RETIRED or HISTORICAL lifecycle state, plus explicit APPROVED allocation evidence, approval reference and scope. Legacy test records must remain typed as LEGACY_TEST and sourced from `docs/test-matrix.md`.

## 5. Fail-closed behavior

The validator blocks global PASS when:
- the manifest or structured registry is missing, malformed or not approved;
- any NG-01 through NG-10 decision is not APPROVED;
- the source commit is absent, malformed or differs from current Git HEAD;
- tracked/scanned file counts differ;
- inventory or classification review is incomplete;
- any occurrence remains unclassified;
- a domain token lacks approval in a policy-owned catalogue;
- aliases are supplied without a separately approved migration policy.

It fails validation for duplicate IDs, invalid syntax, type/owner mismatch, missing source files, unresolved or type-mismatched references, invalid lifecycle values, duplicate local keys and other record-level violations.

The tool does not create IDs, reserve IDs, migrate IDs, modify source records, make network calls, invoke providers or change runtime AIMC configuration.

## 6. Known limitations

1. The scanner detects identifier-shaped text only in its configured text extensions. Unsupported extensions are explicitly recorded as exclusions; they are not silently treated as scanned. Binary contents are not inspected.
2. The scanner cannot distinguish a definition from a citation, code example, range endpoint or historical mention. All hits remain UNCLASSIFIED.
3. The structured registry is not populated yet. The current repository therefore cannot receive a global PASS.
4. Domain-qualified canonical IDs remain blocked until an approved domain catalogue is added to the normative policy; the data registry cannot approve its own domain tokens.
5. The occurrence ledger is manually reviewed. The validator checks exact scanner coverage, source coordinates and internal linkage, but does not independently prove that a reviewer classified each source occurrence semantically correctly.
6. Alias resolution and migration are not implemented.
7. No CI workflow or runtime AIMC integration is added.
8. Scanner coverage enforcement was strengthened in v0.2.0, but the updated tests have not yet been executed in a controlled local checkout.

## 7. Test plan

The unit tests cover:
- valid structured registry;
- duplicate global ID;
- unresolved and type-mismatched references;
- incomplete inventory and unapproved policy;
- unapproved domain token;
- plan-local uniqueness per scope;
- legacy test ID compatibility;
- path traversal rejection;
- unclassified occurrence blocking;
- scanner token boundaries, locations and repeated occurrences.

Execution must be performed in a controlled local checkout using the pinned branch commit. Record the exact Python version, dependency version, command, exit code, report hash and test output before changing any status to PASS.

## 8. Current disposition

- Validator core: IMPLEMENTED IN FEATURE BRANCH.
- Discovery scanner: IMPLEMENTED IN FEATURE BRANCH.
- Structured registry: TEMPLATE ONLY; NOT POPULATED.
- Automated tests: 31 methods by source inspection (26 validator + 5 scanner); WRITTEN / NOT EXECUTED.
- Repository-wide semantic classification: NOT COMPLETE.
- Global uniqueness: NOT ESTABLISHED.
- CI / Runtime integration: NOT IMPLEMENTED.
- PR / merge / release: NOT AUTHORIZED.

AUD-004 remains PARTIALLY_RESOLVED. Implementation does not close the audit finding until complete inventory, execution evidence, defect resolution and independent review are recorded.
