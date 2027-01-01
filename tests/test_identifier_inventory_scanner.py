"""Tests for discovery-only identifier occurrence scanning."""
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

from tools.identifier_inventory_scanner import scan_text, scan_repository


class IdentifierInventoryScannerTests(unittest.TestCase):
    def test_finds_global_and_plan_local_identifiers(self):
        text = "ADR-001 and API-GOV-002; local E2E-S03 and WF-COMP-S04."
        matches = scan_text("docs/example.md", text)
        self.assertEqual(
            [item["token"] for item in matches],
            ["ADR-001", "API-GOV-002", "E2E-S03", "WF-COMP-S04"],
        )
        self.assertTrue(all(item["classification"] == "UNCLASSIFIED" for item in matches))

    def test_preserves_occurrence_location(self):
        matches = scan_text("docs/example.md", "first\n  REL-020 appears here")
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["line"], 2)
        self.assertEqual(matches[0]["column"], 3)

    def test_ignores_partial_identifier_substrings(self):
        matches = scan_text("docs/example.md", "XADR-0010 and ADR-001x are not exact tokens")
        self.assertEqual(matches, [])

    def test_repeated_occurrences_are_not_deduplicated(self):
        matches = scan_text("docs/example.md", "ADR-001 is cited twice: ADR-001")
        self.assertEqual(len(matches), 2)

    def test_scanner_coverage_metadata_distinguishes_exclusions_and_errors(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "readable.md").write_text("ADR-001\n", encoding="utf-8")
            (root / "binary.bin").write_bytes(bytes([0, 1]))
            (root / "invalid.md").write_bytes(bytes([255, 254]))
            with patch("tools.identifier_inventory_scanner.tracked_paths", return_value=[
                "readable.md", "binary.bin", "invalid.md"
            ]), patch("tools.identifier_inventory_scanner.subprocess.run") as run:
                run.return_value.stdout = "a" * 40
                result = scan_repository(root)

        self.assertEqual(result["tracked_file_count"], 3)
        self.assertEqual(result["scanned_file_count"], 1)
        self.assertEqual(result["excluded_file_count"], 1)
        self.assertEqual([item["path"] for item in result["excluded_paths"]], ["binary.bin"])
        self.assertEqual([item["path"] for item in result["scan_errors"]], ["invalid.md"])
        self.assertFalse(result["coverage_complete"])
        self.assertEqual(result["occurrence_count"], 1)


if __name__ == "__main__":
    unittest.main()
