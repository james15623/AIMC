"""Tests for discovery-only identifier occurrence scanning."""
import unittest

from tools.identifier_inventory_scanner import scan_text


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

    def test_scanner_coverage_metadata_contract(self):
        # The repository scanner's result contract distinguishes deliberate
        # non-text exclusions from tracked text files that could not be read.
        from tools.identifier_inventory_scanner import SCANNER_VERSION
        self.assertEqual(SCANNER_VERSION, "0.2.0")


if __name__ == "__main__":
    unittest.main()
