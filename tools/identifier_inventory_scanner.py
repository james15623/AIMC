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


SCANNER_VERSION = "0.1.0"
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
    skipped: list[str] = []
    occurrences: list[dict[str, object]] = []

    for relative in paths:
        file_path = (root / relative).resolve()
        try:
            file_path.relative_to(root)
        except ValueError:
            skipped.append(relative)
            continue
        if not file_path.is_file() or file_path.suffix.lower() not in TEXT_SUFFIXES:
            skipped.append(relative)
            continue
        try:
            content = file_path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            skipped.append(relative)
            continue
        scanned += 1
        occurrences.extend(scan_text(relative, content))

    return {
        "scanner_version": SCANNER_VERSION,
        "source_commit": commit,
        "tracked_file_count": len(paths),
        "scanned_file_count": scanned,
        "skipped_paths": skipped,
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
