#!/usr/bin/env python3
"""Inventory identifier-shaped occurrences without guessing their meaning.

Every match is emitted as UNCLASSIFIED. The output is discovery evidence only,
not a canonical record registry and never a PASS result.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path


SCANNER_VERSION = "0.2.0"
ID_PATTERN = re.compile(
    r"(?<![A-Za-z0-9])"
    r"(?:WF-COMP-S[0-9]{2}|E2E-S[0-9]{2}|[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-[0-9]{3})"
    r"(?![A-Za-z0-9])"
)
TEXT_SUFFIXES = {".md", ".yaml", ".yml", ".py", ".toml", ".json", ".txt", ".ini", ".cfg", ".example", ".sh", ".ps1", ".sql", ".xml"}


def scan_text(path: str, content: str) -> list[dict[str, object]]:
    """Return every identifier-shaped occurrence as explicitly unclassified."""
    occurrences: list[dict[str, object]] = []
    for line_number, line in enumerate(content.splitlines(), start=1):
        for match in ID_PATTERN.finditer(line):
            occurrences.append({
                "token": match.group(0),
                "source_path": path,
                "line": line_number,
                "column": match.start() + 1,
                "classification": "UNCLASSIFIED",
            })
    return occurrences


def tracked_paths(root: Path) -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return sorted(item.decode("utf-8", errors="strict") for item in result.stdout.split(b"\0") if item)


def scan_repository(root: Path) -> dict[str, object]:
    """Scan tracked text files at the current Git HEAD; do not classify matches."""
    root = root.resolve()
    commit_result = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    commit = commit_result.stdout.strip()
    paths = tracked_paths(root)
    scanned = 0
    excluded: list[dict[str, str]] = []
    scan_errors: list[dict[str, str]] = []
    occurrences: list[dict[str, object]] = []

    for relative in paths:
        file_path = (root / relative).resolve()
        try:
            file_path.relative_to(root)
        except ValueError:
            scan_errors.append({"path": relative, "reason": "resolved path escapes repository root"})
            continue
        if not file_path.is_file():
            scan_errors.append({"path": relative, "reason": "tracked path is missing or is not a regular file"})
            continue
        if Path(relative).suffix.lower() not in TEXT_SUFFIXES:
            excluded.append({"path": relative, "reason": "file extension is outside the scanner text allowlist"})
            continue
        try:
            content = file_path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            scan_errors.append({"path": relative, "reason": f"cannot read tracked text file: {type(exc).__name__}"})
            continue
        scanned += 1
        occurrences.extend(scan_text(relative, content))

    excluded_count = len(excluded)
    coverage_complete = (
        not scan_errors
        and len(paths) == scanned + excluded_count
    )
    return {
        "scanner_version": SCANNER_VERSION,
        "source_commit": commit,
        "tracked_file_count": len(paths),
        "scanned_file_count": scanned,
        "excluded_file_count": excluded_count,
        "excluded_paths": excluded,
        "scan_errors": scan_errors,
        "coverage_complete": coverage_complete,
        # Compatibility field: all non-scanned paths, with reasons in the typed fields above.
        "skipped_paths": [item["path"] for item in excluded + scan_errors],
        "inventory_complete": False,
        "classification_review": "NOT_STARTED",
        "occurrence_count": len(occurrences),
        "unclassified_occurrences": occurrences,
        "status": "DISCOVERY_ONLY_NOT_VALIDATED",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Git repository root")
    parser.add_argument("--output", type=Path, help="Optional JSON output path")
    args = parser.parse_args(argv)

    try:
        result = scan_repository(args.root)
    except (OSError, subprocess.CalledProcessError) as exc:
        payload = {
            "status": "BLOCKED",
            "error": str(exc),
            "inventory_complete": False,
            "classification_review": "NOT_STARTED",
        }
        sys.stdout.write(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
        return 2

    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        output = args.output if args.output.is_absolute() else args.root / args.output
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(rendered, encoding="utf-8")
    sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
