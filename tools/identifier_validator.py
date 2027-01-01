#!/usr/bin/env python3
"""Fail-closed validator for an explicitly classified AIMC identifier registry.

This tool validates structured records. It deliberately does not infer canonical
records from Markdown/YAML token occurrences. An incomplete inventory is BLOCKED.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import subprocess
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover - exercised by CLI environments
    yaml = None


EXIT_CODES = {"PASS": 0, "FAIL": 1, "BLOCKED": 2, "NOT_RUN": 3}
EXPECTED_ENTITY_TYPES = {
    "API": "API_ENDPOINT",
    "TEST": "TEST_CASE",
    "RLS": "RELEASE_RECORD",
    "SEC": "SEC_CONTROL",
}
LEGACY_TEST_RANGES = {
    "API": (1, 14), "REL": (1, 20), "BUD": (1, 31), "CFG": (1, 14),
    "DB": (1, 15), "MAP": (1, 16), "WIN": (1, 20), "RUN": (1, 10),
    "EGR": (1, 7), "GIT": (1, 11), "DOC": (1, 18), "MOCK": (1, 10),
    "PRV": (1, 22),
}
LIFECYCLE_STATES = {
    "DRAFT", "PROPOSED", "ACCEPTED", "DEPRECATED",
    "RETIRED", "HISTORICAL", "UNRESOLVED",
}


class InputError(Exception):
    """Raised when required input is missing or structurally unusable."""


def _load_yaml(path: Path) -> Any:
    if yaml is None:
        raise InputError("PyYAML is required; install requirements-validator.txt")
    try:
        with path.open("r", encoding="utf-8") as stream:
            return yaml.safe_load(stream)
    except FileNotFoundError as exc:
        raise InputError(f"Required input not found: {path}") from exc
    except (OSError, yaml.YAMLError) as exc:
        raise InputError(f"Cannot read YAML input {path}: {exc}") from exc


def _pattern_from_manifest(pattern: str) -> re.Pattern[str]:
    escaped = re.escape(pattern)
    escaped = escaped.replace(re.escape("<DOMAIN>"), r"[A-Z][A-Z0-9]*")
    escaped = escaped.replace("NNN", r"[0-9]{3}")
    escaped = escaped.replace("SNN", r"S[0-9]{2}")
    return re.compile(r"^" + escaped + r"$")


def _safe_source(root: Path, relative: str) -> Path | None:
    if not isinstance(relative, str) or not relative.strip():
        return None
    candidate = (root / relative).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError:
        return None
    return candidate if candidate.is_file() else None


def validate(
    policy: Any,
    registry: Any,
    root: Path,
    expected_commit: str | None = None,
    actual_occurrences: list[dict[str, Any]] | None = None,
    actual_scan: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Validate a structured registry against the approved policy manifest."""
    errors: list[dict[str, str]] = []
    blockers: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []

    def issue(target: list[dict[str, str]], code: str, message: str) -> None:
        target.append({"code": code, "message": message})

    if not isinstance(policy, dict) or not isinstance(policy.get("policy"), dict):
        return {"status": "BLOCKED", "errors": [], "blockers": [
            {"code": "POLICY_SCHEMA", "message": "Policy manifest has no policy mapping."}
        ], "warnings": [], "summary": {}}

    p = policy["policy"]
    if p.get("status") != "APPROVED" or not p.get("version"):
        issue(blockers, "POLICY_NOT_APPROVED", "Policy must have APPROVED status and a version.")

    decisions = p.get("decisions")
    required_decisions = {f"NG-{i:02d}" for i in range(1, 11)}
    if not isinstance(decisions, dict) or not required_decisions.issubset(decisions):
        issue(blockers, "POLICY_DECISIONS_MISSING", "Manifest must contain NG-01 through NG-10.")
    else:
        for decision_id in sorted(required_decisions):
            if not isinstance(decisions[decision_id], dict) or decisions[decision_id].get("status") != "APPROVED":
                issue(blockers, "POLICY_DECISION_UNAPPROVED", f"{decision_id} is not APPROVED.")

    catalogue = policy.get("namespace_catalogue")
    if not isinstance(catalogue, dict) or not catalogue:
        issue(blockers, "NAMESPACE_CATALOGUE_MISSING", "Policy namespace_catalogue is missing.")

    if not isinstance(registry, dict):
        issue(blockers, "REGISTRY_SCHEMA", "Record registry must be a YAML mapping.")
        registry = {}

    inventory_complete = registry.get("inventory_complete") is True
    if not inventory_complete:
        issue(blockers, "INVENTORY_INCOMPLETE", "Registry does not attest a complete, classified inventory.")
    source_commit = registry.get("source_commit")
    if not isinstance(source_commit, str) or not re.fullmatch(r"[0-9a-f]{40,64}", source_commit):
        issue(blockers, "SOURCE_COMMIT_INVALID", "Registry must pin a full lowercase Git commit SHA.")
    tracked_count = registry.get("tracked_file_count")
    scanned_count = registry.get("scanned_file_count")
    if (
        not isinstance(tracked_count, int) or isinstance(tracked_count, bool)
        or not isinstance(scanned_count, int) or isinstance(scanned_count, bool)
    ):
        issue(blockers, "FILE_COVERAGE_INCOMPLETE", "tracked_file_count and scanned_file_count must be non-negative integers.")
    elif tracked_count < 0 or scanned_count < 0:
        issue(blockers, "FILE_COVERAGE_INCOMPLETE", "tracked_file_count and scanned_file_count cannot be negative.")
    if registry.get("classification_review") != "COMPLETE":
        issue(blockers, "CLASSIFICATION_REVIEW_INCOMPLETE", "classification_review must be COMPLETE before a global PASS.")
    if expected_commit and source_commit != expected_commit:
        issue(blockers, "SOURCE_COMMIT_MISMATCH", "Registry source_commit does not match the checked-out Git HEAD.")

    if actual_scan is None:
        issue(blockers, "SCANNER_EVIDENCE_MISSING", "A fresh scanner evidence object is required; direct registry-only validation is not permitted.")
    else:
        if not isinstance(actual_scan, dict):
            issue(blockers, "SCANNER_METADATA_INVALID", "Scanner metadata must be a mapping.")
        else:
            scan_status = actual_scan.get("status")
            if scan_status != "DISCOVERY_ONLY_NOT_VALIDATED":
                issue(blockers, "SCANNER_STATUS_INVALID", "Scanner status is missing or unexpected.")
            scan_commit = actual_scan.get("source_commit")
            if not isinstance(scan_commit, str) or scan_commit != source_commit:
                issue(blockers, "SCANNER_SOURCE_COMMIT_MISMATCH", "Scanner source commit does not match the registry source commit.")
            scan_tracked = actual_scan.get("tracked_file_count")
            scan_scanned = actual_scan.get("scanned_file_count")
            scan_excluded = actual_scan.get("excluded_file_count")
            excluded_paths = actual_scan.get("excluded_paths")
            scan_errors = actual_scan.get("scan_errors")
            if (
                not isinstance(scan_tracked, int) or isinstance(scan_tracked, bool)
                or not isinstance(scan_scanned, int) or isinstance(scan_scanned, bool)
                or not isinstance(scan_excluded, int) or isinstance(scan_excluded, bool)
                or not isinstance(excluded_paths, list)
                or not isinstance(scan_errors, list)
                or scan_excluded != len(excluded_paths)
                or scan_tracked != scan_scanned + scan_excluded
            ):
                issue(blockers, "SCANNER_COVERAGE_METADATA_INVALID", "Scanner tracked/scanned/excluded counts do not reconcile with the exclusion ledger.")
            if scan_errors:
                issue(blockers, "SCANNER_READ_ERRORS", f"{len(scan_errors)} tracked paths could not be safely scanned.")
            if actual_scan.get("coverage_complete") is not True or scan_errors:
                issue(blockers, "SCANNER_COVERAGE_INCOMPLETE", "Scanner did not establish complete coverage of tracked paths.")
            if (
                isinstance(tracked_count, int) and not isinstance(tracked_count, bool)
                and isinstance(scanned_count, int) and not isinstance(scanned_count, bool)
                and isinstance(scan_tracked, int) and not isinstance(scan_tracked, bool)
                and isinstance(scan_scanned, int) and not isinstance(scan_scanned, bool)
                and (tracked_count != scan_tracked or scanned_count != scan_scanned)
            ):
                issue(blockers, "REGISTRY_SCANNER_COUNTS_MISMATCH", "Registry file counts do not match the actual scanner metadata.")

    records = registry.get("records")
    references = registry.get("references", [])
    local_keys = registry.get("local_keys", [])
    unclassified = registry.get("unclassified_occurrences", [])
    aliases = registry.get("aliases", [])
    occurrence_ledger = registry.get("occurrence_ledger")
    scanner_occurrence_count = registry.get("scanner_occurrence_count")

    if not isinstance(records, list):
        issue(blockers, "RECORDS_MISSING", "Registry records must be a list.")
        records = []
    if not isinstance(references, list):
        issue(blockers, "REFERENCES_SCHEMA", "references must be a list.")
        references = []
    if not isinstance(local_keys, list):
        issue(blockers, "LOCAL_KEYS_SCHEMA", "local_keys must be a list.")
        local_keys = []
    if not isinstance(unclassified, list):
        issue(blockers, "UNCLASSIFIED_SCHEMA", "unclassified_occurrences must be a list.")
        unclassified = []
    if unclassified:
        issue(blockers, "UNCLASSIFIED_OCCURRENCES", f"{len(unclassified)} identifier occurrences remain unclassified.")
    if not isinstance(aliases, list):
        issue(blockers, "ALIASES_SCHEMA", "aliases must be a list.")
        aliases = []
    if aliases:
        issue(blockers, "ALIASES_NOT_ENABLED", "Alias resolution is disabled until a separately approved migration policy and evidence exist.")
    if not isinstance(occurrence_ledger, list):
        issue(blockers, "OCCURRENCE_LEDGER_MISSING", "occurrence_ledger must enumerate every scanner match.")
        occurrence_ledger = []
    if not isinstance(scanner_occurrence_count, int) or isinstance(scanner_occurrence_count, bool) or scanner_occurrence_count != len(occurrence_ledger):
        issue(blockers, "OCCURRENCE_COVERAGE_MISMATCH", "scanner_occurrence_count must equal the reviewed occurrence_ledger length.")

    if actual_occurrences is not None:
        def occurrence_key(item: dict[str, Any]) -> tuple[Any, Any, Any, Any]:
            return (item.get("token"), item.get("source_path"), item.get("line"), item.get("column"))

        expected_keys = sorted((occurrence_key(item) for item in actual_occurrences if isinstance(item, dict)), key=repr)
        ledger_keys = sorted((occurrence_key(item) for item in occurrence_ledger if isinstance(item, dict)), key=repr)
        if expected_keys != ledger_keys:
            issue(
                blockers,
                "OCCURRENCE_LEDGER_SOURCE_MISMATCH",
                "The reviewed occurrence ledger does not exactly match the scanner output for the pinned repository tree.",
            )

    ids: dict[str, dict[str, Any]] = {}
    record_keys: dict[tuple[str, str], str] = {}
    source_rows = 0
    # Domain tokens must come from the normative policy, never from the data registry.
    domain_policy = policy.get("domain_catalogue")
    approved_domains: list[str] = []
    if isinstance(domain_policy, dict) and domain_policy.get("status") == "APPROVED":
        candidate_domains = domain_policy.get("allowed_domains", [])
        if isinstance(candidate_domains, list) and all(
            isinstance(item, str) and re.fullmatch(r"[A-Z][A-Z0-9]*", item)
            for item in candidate_domains
        ):
            approved_domains = candidate_domains
        else:
            issue(blockers, "DOMAIN_POLICY_INVALID", "Approved domain_catalogue.allowed_domains must contain uppercase domain tokens.")
    if registry.get("approved_domains"):
        issue(blockers, "DOMAIN_CATALOGUE_UNTRUSTED", "approved_domains cannot be self-declared by the record registry; use the policy-owned domain catalogue.")

    for index, record in enumerate(records):
        label = f"records[{index}]"
        if not isinstance(record, dict):
            issue(blockers, "RECORD_SCHEMA", f"{label} must be a mapping.")
            continue
        identifier = record.get("id")
        kind = record.get("kind")
        entity_type = record.get("entity_type")
        owner = record.get("owner_registry")
        record_key = record.get("record_key")
        status = record.get("status")
        source_path = record.get("source_path")

        missing = [field for field, value in (
            ("id", identifier), ("kind", kind), ("entity_type", entity_type),
            ("owner_registry", owner), ("record_key", record_key),
            ("status", status), ("source_path", source_path)
        ) if not isinstance(value, str) or not value.strip()]
        if missing:
            issue(blockers, "RECORD_FIELDS_MISSING", f"{label} missing: {', '.join(missing)}.")
            continue
        if status not in LIFECYCLE_STATES:
            issue(errors, "INVALID_LIFECYCLE", f"{label} has unsupported lifecycle state {status!r}.")
        if not _safe_source(root, source_path):
            issue(errors, "INVALID_SOURCE_PATH", f"{label} source_path is missing or escapes repository root: {source_path!r}.")
        else:
            source_rows += 1

        if identifier in ids:
            issue(errors, "DUPLICATE_GLOBAL_ID", f"{identifier!r} is defined by multiple canonical records.")
        else:
            ids[identifier] = record

        key = (entity_type, record_key)
        if key in record_keys and record_keys[key] != identifier:
            issue(errors, "MULTIPLE_IDS_FOR_RECORD_KEY", f"{record_key!r} maps to multiple IDs for {entity_type}.")
        else:
            record_keys[key] = identifier

        if kind == "legacy_test":
            legacy_prefix = identifier.split("-", 1)[0]
            compatibility = policy.get("compatibility")
            legacy_families = compatibility.get("legacy_test_families") if isinstance(compatibility, dict) else None
            if not isinstance(legacy_families, list) or any(not isinstance(item, str) for item in legacy_families):
                issue(blockers, "LEGACY_FAMILY_POLICY_INVALID", "compatibility.legacy_test_families must be a list of strings.")
                legacy_families = []
            allowed = set(legacy_families)
            bounds = LEGACY_TEST_RANGES.get(legacy_prefix)
            match = re.fullmatch(r"([A-Z]+)-([0-9]{3})", identifier)
            number = int(match.group(2)) if match else None
            if legacy_prefix not in allowed or bounds is None or number is None or not (bounds[0] <= number <= bounds[1]):
                issue(errors, "INVALID_LEGACY_TEST_ID", f"{identifier!r} is outside the audited legacy test ranges.")
            if entity_type != "LEGACY_TEST":
                issue(errors, "LEGACY_TYPE_MISMATCH", f"{identifier!r} must use entity_type LEGACY_TEST.")
            if source_path != "docs/test-matrix.md":
                issue(errors, "LEGACY_SOURCE_MISMATCH", f"{identifier!r} must remain sourced from docs/test-matrix.md.")
            if owner != "Legacy Test Matrix":
                issue(errors, "LEGACY_OWNER_MISMATCH", f"{identifier!r} must be owned by Legacy Test Matrix.")
            continue

        if kind == "plan_local":
            issue(errors, "LOCAL_KEY_IN_CANONICAL_RECORDS", f"{identifier!r} belongs in local_keys, not records.")
            continue
        if kind != "canonical":
            issue(errors, "UNKNOWN_RECORD_KIND", f"{label} has unsupported kind {kind!r}.")
            continue

        namespace = record.get("namespace")
        if not isinstance(namespace, str) or not isinstance(catalogue, dict) or namespace not in catalogue:
            issue(errors, "UNKNOWN_NAMESPACE", f"{identifier!r} uses unknown or unregistered namespace {namespace!r}.")
            continue
        if namespace in {"E2E", "WF-COMP"}:
            issue(errors, "PLAN_LOCAL_NAMESPACE_AS_CANONICAL", f"{identifier!r} must be declared under local_keys, not canonical records.")
            continue
        spec = catalogue[namespace]
        if not isinstance(spec, dict) or not isinstance(spec.get("pattern"), str):
            issue(blockers, "NAMESPACE_SPEC_INVALID", f"Namespace {namespace!r} has no usable pattern.")
            continue
        try:
            identifier_pattern = _pattern_from_manifest(spec["pattern"])
        except re.error as exc:
            issue(blockers, "NAMESPACE_PATTERN_INVALID", f"Namespace {namespace!r} has an invalid pattern: {exc}.")
            continue
        expected_entity_type = EXPECTED_ENTITY_TYPES.get(namespace, namespace)
        if entity_type != expected_entity_type:
            issue(errors, "ENTITY_TYPE_MISMATCH", f"{identifier!r} must use entity_type {expected_entity_type!r}, not {entity_type!r}.")
        if owner != spec.get("owner"):
            issue(errors, "OWNER_MISMATCH", f"{identifier!r} owner {owner!r} does not match policy owner {spec.get('owner')!r}.")
        if not identifier_pattern.fullmatch(identifier):
            issue(errors, "IDENTIFIER_SYNTAX", f"{identifier!r} does not match {namespace} pattern {spec['pattern']!r}.")
        if "<DOMAIN>" in spec["pattern"]:
            domain_match = re.search(r"^[A-Z]+-([A-Z][A-Z0-9]*)-[0-9]{3}$", identifier)
            if not domain_match or domain_match.group(1) not in approved_domains:
                issue(blockers, "DOMAIN_NOT_APPROVED", f"{identifier!r} has no approved domain token in policy.domain_catalogue.")
        approval = record.get("approval")
        if status not in {"ACCEPTED", "DEPRECATED", "RETIRED", "HISTORICAL"}:
            issue(blockers, "CANONICAL_ALLOCATION_NOT_ACCEPTED", f"Canonical ID {identifier!r} has no accepted or historically accepted lifecycle state.")
        if not isinstance(approval, dict):
            issue(blockers, "APPROVAL_EVIDENCE_MISSING", f"Canonical ID {identifier!r} has no approval evidence.")
        elif approval.get("state") != "APPROVED":
            issue(blockers, "APPROVAL_NOT_APPROVED", f"Canonical ID {identifier!r} must carry APPROVED approval state.")
        elif not all(
            isinstance(approval.get(field), str) and approval[field].strip()
            for field in ("approval_reference", "scope")
        ):
            issue(blockers, "APPROVAL_PROVENANCE_INCOMPLETE", f"Canonical ID {identifier!r} requires approval_reference and scope.")
        decisions_map = p.get("decisions") if isinstance(p.get("decisions"), dict) else {}
        ng08 = decisions_map.get("NG-08") if isinstance(decisions_map.get("NG-08"), dict) else {}
        approval_states = ng08.get("approval_state")
        if not isinstance(approval_states, list) or any(not isinstance(item, str) for item in approval_states):
            issue(blockers, "APPROVAL_STATE_POLICY_INVALID", "NG-08 approval_state must be a list of strings.")
            approval_states = []
        allowed_approval_states = set(approval_states)
        if isinstance(approval, dict) and approval.get("state") not in allowed_approval_states:
            issue(errors, "APPROVAL_STATE_INVALID", f"{identifier!r} has an invalid approval state.")

    local_seen: set[tuple[str, str]] = set()
    for index, item in enumerate(local_keys):
        label = f"local_keys[{index}]"
        if not isinstance(item, dict):
            issue(blockers, "LOCAL_KEY_SCHEMA", f"{label} must be a mapping.")
            continue
        identifier, scope, source_path = item.get("id"), item.get("owner_scope"), item.get("source_path")
        if not all(isinstance(v, str) and v.strip() for v in (identifier, scope, source_path)):
            issue(blockers, "LOCAL_KEY_FIELDS_MISSING", f"{label} requires id, owner_scope and source_path.")
            continue
        if not re.fullmatch(r"(?:E2E-S[0-9]{2}|WF-COMP-S[0-9]{2})", identifier):
            issue(errors, "LOCAL_KEY_SYNTAX", f"{identifier!r} is not an approved plan-local scenario form.")
        if not _safe_source(root, source_path):
            issue(errors, "LOCAL_KEY_SOURCE_INVALID", f"{identifier!r} source path is missing or outside repository root.")
        pair = (scope, identifier)
        if pair in local_seen:
            issue(errors, "DUPLICATE_LOCAL_KEY", f"{identifier!r} is duplicated within scope {scope!r}.")
        local_seen.add(pair)

    for index, reference in enumerate(references):
        label = f"references[{index}]"
        if not isinstance(reference, dict):
            issue(blockers, "REFERENCE_SCHEMA", f"{label} must be a mapping.")
            continue
        target = reference.get("id")
        expected_type = reference.get("expected_entity_type")
        source_path = reference.get("source_path")
        if not all(isinstance(v, str) and v.strip() for v in (target, expected_type, source_path)):
            issue(blockers, "REFERENCE_FIELDS_MISSING", f"{label} requires id, expected_entity_type and source_path.")
            continue
        if not _safe_source(root, source_path):
            issue(errors, "REFERENCE_SOURCE_INVALID", f"{label} source path is missing or outside repository root.")
        target_record = ids.get(target)
        if target_record is None:
            issue(errors, "UNRESOLVED_REFERENCE", f"{label} references unknown canonical ID {target!r}.")
        elif target_record.get("entity_type") != expected_type:
            issue(errors, "REFERENCE_TYPE_MISMATCH", f"{label} expects {expected_type!r} but {target!r} is {target_record.get('entity_type')!r}.")

    allowed_classifications = {
        "CANONICAL_DEFINITION", "REFERENCE", "ALIAS_DEFINITION",
        "RANGE_DECLARATION", "EXAMPLE_OR_PLACEHOLDER", "HISTORICAL_MENTION",
        "PLAN_LOCAL_SCENARIO", "EXTERNAL_REFERENCE", "UNCLASSIFIED",
    }
    for index, occurrence in enumerate(occurrence_ledger):
        label = f"occurrence_ledger[{index}]"
        if not isinstance(occurrence, dict):
            issue(blockers, "OCCURRENCE_SCHEMA", f"{label} must be a mapping.")
            continue
        token = occurrence.get("token")
        source_path = occurrence.get("source_path")
        line = occurrence.get("line")
        column = occurrence.get("column")
        classification = occurrence.get("classification")
        if (
            not isinstance(token, str) or not isinstance(source_path, str)
            or not isinstance(line, int) or isinstance(line, bool)
            or not isinstance(column, int) or isinstance(column, bool)
        ):
            issue(blockers, "OCCURRENCE_FIELDS_MISSING", f"{label} requires token, source_path, line and column.")
            continue
        if line < 1 or column < 1:
            issue(errors, "OCCURRENCE_LOCATION_INVALID", f"{label} line and column must be positive integers.")
        if classification not in allowed_classifications:
            issue(blockers, "OCCURRENCE_CLASSIFICATION_INVALID", f"{label} has unsupported classification {classification!r}.")
            continue
        occurrence_source = _safe_source(root, source_path)
        if occurrence_source is None:
            issue(errors, "OCCURRENCE_SOURCE_INVALID", f"{label} source path is missing or outside repository root.")
        else:
            try:
                source_lines = occurrence_source.read_text(encoding="utf-8").splitlines()
                if line > len(source_lines):
                    issue(errors, "OCCURRENCE_LOCATION_MISMATCH", f"{label} line does not exist in {source_path!r}.")
                else:
                    source_line = source_lines[line - 1]
                    start = column - 1
                    end = start + len(token)
                    before = source_line[start - 1] if start > 0 and start <= len(source_line) else ""
                    after = source_line[end] if end < len(source_line) else ""
                    if (
                        start < 0 or source_line[start:end] != token
                        or (before and before.isalnum())
                        or (after and after.isalnum())
                    ):
                        issue(errors, "OCCURRENCE_LOCATION_MISMATCH", f"{label} token and column do not match source content.")
            except (OSError, UnicodeError):
                issue(errors, "OCCURRENCE_SOURCE_UNREADABLE", f"{label} source file cannot be read as UTF-8.")
        if classification == "UNCLASSIFIED":
            issue(blockers, "UNCLASSIFIED_OCCURRENCE", f"{token!r} at {source_path}:{line}:{column} is unclassified.")
        elif classification == "ALIAS_DEFINITION":
            issue(blockers, "ALIAS_DEFINITION_BLOCKED", f"{token!r} is an alias definition but alias resolution is not enabled.")
        elif classification in {"CANONICAL_DEFINITION", "REFERENCE"}:
            target_id = occurrence.get("target_id")
            if target_id != token or target_id not in ids:
                issue(errors, "OCCURRENCE_TARGET_INVALID", f"{label} must point to an existing canonical/legacy record with the same ID.")
            elif classification == "CANONICAL_DEFINITION":
                if ids[target_id].get("source_path") != source_path:
                    issue(errors, "CANONICAL_SOURCE_MISMATCH", f"{label} is not at the authoritative source path for {target_id!r}.")
            elif not any(ref.get("id") == target_id and ref.get("source_path") == source_path for ref in references if isinstance(ref, dict)):
                issue(errors, "REFERENCE_OCCURRENCE_NOT_REGISTERED", f"{label} has no matching explicit reference record.")
        elif classification == "PLAN_LOCAL_SCENARIO":
            scope = occurrence.get("owner_scope")
            if not any(item.get("id") == token and item.get("owner_scope") == scope and item.get("source_path") == source_path for item in local_keys if isinstance(item, dict)):
                issue(errors, "LOCAL_OCCURRENCE_NOT_REGISTERED", f"{label} has no matching plan-local key.")
        elif classification in {"RANGE_DECLARATION", "EXAMPLE_OR_PLACEHOLDER", "HISTORICAL_MENTION", "EXTERNAL_REFERENCE"}:
            if not isinstance(occurrence.get("reason"), str) or not occurrence["reason"].strip():
                issue(blockers, "OCCURRENCE_REASON_MISSING", f"{label} requires a reason for its non-record classification.")

    if errors:
        status = "FAIL"
    elif blockers:
        status = "BLOCKED"
    else:
        status = "PASS"

    return {
        "status": status,
        "policy_version": p.get("version"),
        "source_commit": registry.get("source_commit"),
        "summary": {
            "canonical_and_legacy_records": len(records),
            "references": len(references),
            "plan_local_keys": len(local_keys),
            "source_files_verified": source_rows,
            "unclassified_occurrences": len(unclassified),
            "errors": len(errors),
            "blockers": len(blockers),
            "warnings": len(warnings),
        },
        "errors": errors,
        "blockers": blockers,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Repository root")
    parser.add_argument("--policy", type=Path, default=Path("docs/registry/namespace-policy.yaml"))
    parser.add_argument("--registry", type=Path, default=Path("docs/registry/identifier-records.yaml"))
    parser.add_argument("--output", type=Path, help="Optional JSON report path")
    args = parser.parse_args(argv)

    try:
        root = args.root.resolve()
        policy_path = args.policy if args.policy.is_absolute() else root / args.policy
        registry_path = args.registry if args.registry.is_absolute() else root / args.registry
        policy = _load_yaml(policy_path)
        registry = _load_yaml(registry_path)
        head_result = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=root, check=True,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
        )
        expected_commit = head_result.stdout.strip()
        status_result = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=no"],
            cwd=root, check=True, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, text=True,
        )
        if status_result.stdout.strip():
            raise InputError("Tracked working tree is dirty; commit or discard tracked changes before validation.")
        from tools.identifier_inventory_scanner import scan_repository
        scan_result = scan_repository(root)
        if scan_result.get("source_commit") != expected_commit:
            raise InputError("Scanner source commit changed during validation.")
        result = validate(
            policy, registry, root,
            expected_commit=expected_commit,
            actual_occurrences=scan_result.get("unclassified_occurrences", []),
            actual_scan=scan_result,
        )
    except (InputError, OSError, subprocess.CalledProcessError) as exc:
        result = {
            "status": "BLOCKED",
            "summary": {"errors": 0, "blockers": 1},
            "errors": [],
            "blockers": [{"code": "INPUT_UNAVAILABLE", "message": str(exc)}],
            "warnings": [],
        }

    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        output = args.output if args.output.is_absolute() else root / args.output
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(rendered, encoding="utf-8")
    sys.stdout.write(rendered)
    return EXIT_CODES[result["status"]]


if __name__ == "__main__":
    raise SystemExit(main())
