"""Unit tests for the AIMC fail-closed identifier validator."""
from __future__ import annotations

import copy
import tempfile
import unittest
from pathlib import Path

import yaml

from tools.identifier_validator import validate
from tools.identifier_inventory_scanner import TEXT_SUFFIXES, scan_text


ROOT = Path(__file__).resolve().parents[1]
POLICY = yaml.safe_load((ROOT / "docs/registry/namespace-policy.yaml").read_text(encoding="utf-8"))


class IdentifierValidatorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "docs").mkdir()
        (self.root / "docs" / "source.md").write_text("MOD-999 test source\n", encoding="utf-8")
        (self.root / "docs" / "test-matrix.md").write_text("legacy test source\\n", encoding="utf-8")
        self.policy = copy.deepcopy(POLICY)
        self.registry = {
            "source_commit": "a" * 40,
            "inventory_complete": True,
            "tracked_file_count": 2,
            "scanned_file_count": 2,
            "classification_review": "COMPLETE",
            "approved_domains": [],
            "records": [{
                "id": "MOD-999",
                "kind": "canonical",
                "namespace": "MOD",
                "entity_type": "MOD",
                "owner_registry": "Future Module Registry",
                "record_key": "fixture:module-999",
                "status": "ACCEPTED",
                "source_path": "docs/source.md",
                "approval": {
                    "state": "APPROVED",
                    "approval_reference": "TEST-FIXTURE-APPROVAL",
                    "scope": "unit-test-only",
                },
            }],
            "references": [],
            "local_keys": [],
            "unclassified_occurrences": [],
            "scanner_occurrence_count": 1,
            "occurrence_ledger": [{
                "token": "MOD-999",
                "source_path": "docs/source.md",
                "line": 1,
                "column": 1,
                "classification": "CANONICAL_DEFINITION",
                "target_id": "MOD-999",
            }],
        }

    def tearDown(self) -> None:
        self.temp.cleanup()

    def run_validation(self):
        actual_occurrences = []
        tracked_paths = [path for path in sorted(self.root.rglob("*")) if path.is_file()]
        scanned_paths = [path for path in tracked_paths if path.suffix.lower() in TEXT_SUFFIXES]
        excluded_paths = [
            {"path": path.relative_to(self.root).as_posix(), "reason": "outside test scanner allowlist"}
            for path in tracked_paths if path.suffix.lower() not in TEXT_SUFFIXES
        ]
        for path in scanned_paths:
            relative = path.relative_to(self.root).as_posix()
            actual_occurrences.extend(scan_text(relative, path.read_text(encoding="utf-8")))
        self.registry["tracked_file_count"] = len(tracked_paths)
        self.registry["scanned_file_count"] = len(scanned_paths)
        self.registry["scanner_occurrence_count"] = len(actual_occurrences)
        actual_scan = {
            "status": "DISCOVERY_ONLY_NOT_VALIDATED",
            "source_commit": self.registry["source_commit"],
            "tracked_file_count": len(tracked_paths),
            "scanned_file_count": len(scanned_paths),
            "excluded_file_count": len(excluded_paths),
            "excluded_paths": excluded_paths,
            "scan_errors": [],
            "coverage_complete": True,
        }
        return validate(
            self.policy, self.registry, self.root,
            actual_occurrences=actual_occurrences,
            actual_scan=actual_scan,
        )

    def test_complete_valid_registry_passes(self):
        result = self.run_validation()
        self.assertEqual(result["status"], "PASS")




    def test_api_namespace_uses_namespace_key_not_entity_type(self):
        self.policy["domain_catalogue"] = {
            "status": "APPROVED",
            "allowed_domains": ["GOV"],
        }
        (self.root / "docs" / "source.md").write_text("API-GOV-001 test source\\n", encoding="utf-8")
        self.registry["records"][0].update({
            "id": "API-GOV-001",
            "namespace": "API",
            "entity_type": "API_ENDPOINT",
            "owner_registry": "Future Interface / API Registry",
            "record_key": "fixture:api-gov-001",
        })
        self.registry["occurrence_ledger"][0].update({
            "token": "API-GOV-001",
            "target_id": "API-GOV-001",
        })
        result = self.run_validation()
        self.assertEqual(result["status"], "PASS")

    def test_occurrence_coordinates_must_match_source_content(self):
        self.registry["occurrence_ledger"][0]["column"] = 2
        result = self.run_validation()
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("OCCURRENCE_LOCATION_MISMATCH", {x["code"] for x in result["errors"]})

    def test_approved_historical_canonical_record_remains_valid(self):
        self.registry["records"][0]["status"] = "DEPRECATED"
        result = self.run_validation()
        self.assertEqual(result["status"], "PASS")

    def test_canonical_allocation_without_approval_is_blocked(self):
        self.registry["records"][0].pop("approval")
        result = self.run_validation()
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("APPROVAL_EVIDENCE_MISSING", {x["code"] for x in result["blockers"]})

    def test_out_of_range_legacy_identifier_fails(self):
        self.registry["records"] = [{
            "id": "API-999",
            "kind": "legacy_test",
            "entity_type": "LEGACY_TEST",
            "owner_registry": "Legacy Test Matrix",
            "record_key": "docs/test-matrix.md#API-999",
            "status": "HISTORICAL",
            "source_path": "docs/test-matrix.md",
        }]
        result = self.run_validation()
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("INVALID_LEGACY_TEST_ID", {x["code"] for x in result["errors"]})

    def test_duplicate_global_identifier_fails(self):
        duplicate = copy.deepcopy(self.registry["records"][0])
        duplicate["record_key"] = "fixture:second-record"
        self.registry["records"].append(duplicate)
        result = self.run_validation()
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("DUPLICATE_GLOBAL_ID", {x["code"] for x in result["errors"]})

    def test_unresolved_reference_fails(self):
        self.registry["references"].append({
            "id": "MOD-998",
            "expected_entity_type": "MOD",
            "source_path": "docs/source.md",
        })
        result = self.run_validation()
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("UNRESOLVED_REFERENCE", {x["code"] for x in result["errors"]})

    def test_reference_type_mismatch_fails(self):
        self.registry["references"].append({
            "id": "MOD-999",
            "expected_entity_type": "ADR",
            "source_path": "docs/source.md",
        })
        result = self.run_validation()
        self.assertIn("REFERENCE_TYPE_MISMATCH", {x["code"] for x in result["errors"]})

    def test_incomplete_inventory_is_blocked(self):
        self.registry["inventory_complete"] = False
        result = self.run_validation()
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("INVENTORY_INCOMPLETE", {x["code"] for x in result["blockers"]})


    def test_registry_commit_must_match_checked_out_head(self):
        result = validate(
            self.policy, self.registry, self.root,
            expected_commit="b" * 40,
            actual_occurrences=scan_text("docs/source.md", "MOD-999 test source\n"),
            actual_scan={
                "status": "DISCOVERY_ONLY_NOT_VALIDATED",
                "source_commit": self.registry["source_commit"],
                "tracked_file_count": 2,
                "scanned_file_count": 2,
                "excluded_file_count": 0,
                "excluded_paths": [],
                "scan_errors": [],
                "coverage_complete": True,
            },
        )
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("SOURCE_COMMIT_MISMATCH", {x["code"] for x in result["blockers"]})

    def test_unapproved_policy_decision_is_blocked(self):
        self.policy["policy"]["decisions"]["NG-03"]["status"] = "PENDING"
        result = self.run_validation()
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("POLICY_DECISION_UNAPPROVED", {x["code"] for x in result["blockers"]})

    def test_unapproved_domain_is_blocked(self):
        (self.root / "docs" / "source.md").write_text("API-GOV-001 test source\\n", encoding="utf-8")
        record = self.registry["records"][0]
        record.update({
            "id": "API-GOV-001",
            "namespace": "API",
            "entity_type": "API_ENDPOINT",
            "owner_registry": "Future Interface / API Registry",
        })
        self.registry["occurrence_ledger"][0].update({
            "token": "API-GOV-001", "target_id": "API-GOV-001"
        })
        result = self.run_validation()
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("DOMAIN_NOT_APPROVED", {x["code"] for x in result["blockers"]})

    def test_local_keys_are_unique_per_scope(self):
        self.registry["local_keys"] = [
            {"id": "E2E-S01", "owner_scope": "plan-a", "source_path": "docs/source.md"},
            {"id": "E2E-S01", "owner_scope": "plan-b", "source_path": "docs/source.md"},
        ]
        self.assertEqual(self.run_validation()["status"], "PASS")
        self.registry["local_keys"].append({
            "id": "E2E-S01", "owner_scope": "plan-a", "source_path": "docs/source.md"
        })
        result = self.run_validation()
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("DUPLICATE_LOCAL_KEY", {x["code"] for x in result["errors"]})

    def test_legacy_test_identifier_requires_legacy_type_and_source(self):
        (self.root / "docs" / "test-matrix.md").write_text("legacy test source\\n", encoding="utf-8")
        self.registry["records"] = [{
            "id": "API-001",
            "kind": "legacy_test",
            "entity_type": "LEGACY_TEST",
            "owner_registry": "Legacy Test Matrix",
            "record_key": "docs/test-matrix.md#API-001",
            "status": "HISTORICAL",
            "source_path": "docs/test-matrix.md",
        }]
        self.registry["occurrence_ledger"][0].update({
            "token": "API-001", "target_id": "API-001",
            "source_path": "docs/test-matrix.md",
        })
        result = self.run_validation()
        self.assertEqual(result["status"], "PASS")

    def test_source_path_escape_fails(self):
        self.registry["records"][0]["source_path"] = "../outside.md"
        result = self.run_validation()
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("INVALID_SOURCE_PATH", {x["code"] for x in result["errors"]})



    def test_policy_owned_approved_domain_is_accepted(self):
        self.policy["domain_catalogue"] = {
            "status": "APPROVED",
            "allowed_domains": ["GOV"],
        }
        self.registry["records"][0].update({
            "id": "API-GOV-001",
            "namespace": "API",
            "entity_type": "API_ENDPOINT",
            "owner_registry": "Future Interface / API Registry",
        })
        self.registry["occurrence_ledger"][0].update({
            "token": "API-GOV-001", "target_id": "API-GOV-001"
        })
        result = self.run_validation()
        self.assertEqual(result["status"], "PASS")

    def test_registry_cannot_self_approve_domain(self):
        self.registry["approved_domains"] = ["GOV"]
        (self.root / "docs" / "source.md").write_text("API-GOV-001 test source\\n", encoding="utf-8")
        self.registry["records"][0].update({
            "id": "API-GOV-001",
            "namespace": "API",
            "entity_type": "API_ENDPOINT",
            "owner_registry": "Future Interface / API Registry",
        })
        self.registry["occurrence_ledger"][0].update({
            "token": "API-GOV-001", "target_id": "API-GOV-001"
        })
        result = self.run_validation()
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("DOMAIN_CATALOGUE_UNTRUSTED", {x["code"] for x in result["blockers"]})

    def test_aliases_are_blocked_without_migration_policy(self):
        self.registry["aliases"] = [{
            "alias_id": "MOD-998",
            "canonical_id": "MOD-999",
        }]
        result = self.run_validation()
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("ALIASES_NOT_ENABLED", {x["code"] for x in result["blockers"]})

    def test_plan_local_namespace_cannot_be_canonical(self):
        record = self.registry["records"][0]
        record.update({
            "id": "E2E-S01",
            "namespace": "E2E",
            "entity_type": "E2E",
            "owner_registry": "Owning end-to-end verification plan",
        })
        self.registry["occurrence_ledger"][0].update({
            "token": "E2E-S01", "target_id": "E2E-S01"
        })
        result = self.run_validation()
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("PLAN_LOCAL_NAMESPACE_AS_CANONICAL", {x["code"] for x in result["errors"]})

    def test_occurrence_count_mismatch_is_blocked(self):
        self.registry["occurrence_ledger"].append(copy.deepcopy(self.registry["occurrence_ledger"][0]))
        result = self.run_validation()
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("OCCURRENCE_COVERAGE_MISMATCH", {x["code"] for x in result["blockers"]})

    def test_occurrence_ledger_must_match_actual_scanner_output(self):
        self.registry["occurrence_ledger"][0]["token"] = "MOD-998"
        result = self.run_validation()
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("OCCURRENCE_LEDGER_SOURCE_MISMATCH", {x["code"] for x in result["blockers"]})

    def test_unclassified_occurrences_block_global_pass(self):
        self.registry["unclassified_occurrences"] = [{"token": "ADR-001", "source_path": "docs/source.md"}]
        result = self.run_validation()
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("UNCLASSIFIED_OCCURRENCES", {x["code"] for x in result["blockers"]})


    def test_direct_validation_without_fresh_scanner_evidence_is_blocked(self):
        result = validate(self.policy, self.registry, self.root)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("SCANNER_EVIDENCE_MISSING", {x["code"] for x in result["blockers"]})

    def test_scanner_read_error_blocks_global_pass(self):
        actual_occurrences = scan_text("docs/source.md", "MOD-999 test source\n")
        self.registry["tracked_file_count"] = 3
        self.registry["scanned_file_count"] = 2
        actual_scan = {
            "status": "DISCOVERY_ONLY_NOT_VALIDATED",
            "source_commit": self.registry["source_commit"],
            "tracked_file_count": 3,
            "scanned_file_count": 2,
            "excluded_file_count": 0,
            "excluded_paths": [],
            "scan_errors": [{"path": "docs/bad.md", "reason": "cannot read tracked text file: UnicodeDecodeError"}],
            "coverage_complete": False,
        }
        result = validate(
            self.policy, self.registry, self.root,
            actual_occurrences=actual_occurrences,
            actual_scan=actual_scan,
        )
        self.assertEqual(result["status"], "BLOCKED")
        codes = {x["code"] for x in result["blockers"]}
        self.assertIn("SCANNER_READ_ERRORS", codes)
        self.assertIn("SCANNER_COVERAGE_INCOMPLETE", codes)

    def test_registry_file_counts_must_match_scanner_metadata(self):
        actual_occurrences = scan_text("docs/source.md", "MOD-999 test source\n")
        self.registry["tracked_file_count"] = 99
        self.registry["scanned_file_count"] = 99
        actual_scan = {
            "status": "DISCOVERY_ONLY_NOT_VALIDATED",
            "source_commit": self.registry["source_commit"],
            "tracked_file_count": 2,
            "scanned_file_count": 2,
            "excluded_file_count": 0,
            "excluded_paths": [],
            "scan_errors": [],
            "coverage_complete": True,
        }
        result = validate(
            self.policy, self.registry, self.root,
            actual_occurrences=actual_occurrences,
            actual_scan=actual_scan,
        )
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("REGISTRY_SCANNER_COUNTS_MISMATCH", {x["code"] for x in result["blockers"]})


if __name__ == "__main__":
    unittest.main()
