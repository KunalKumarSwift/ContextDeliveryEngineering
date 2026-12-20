#!/usr/bin/env python3
"""CI guardrail for the mobile-context repo.

Checks, for every folder under features/ (except names starting with "_"):
  1. Required files exist.
  2. acceptance.feature has at least one scenario and every scenario has a unique @AC-nnn tag.
  3. last_reviewed in spec.md is not older than MAX_AGE_DAYS.
  4. spec.md has no unfilled <placeholders> once status is not "draft".
Optionally, with --tests-dir, every @AC tag must appear somewhere in that directory.

Usage:
  python3 scripts/check_context.py
  python3 scripts/check_context.py --tests-dir ../ios-app/Tests --feature payments

Uses only the Python standard library.
"""
import argparse
import datetime as dt
import re
import sys
from pathlib import Path

REQUIRED = [
    "spec.md",
    "acceptance.feature",
    "contract.openapi.yaml",
    "analytics.md",
    "edge-cases.md",
]
MAX_AGE_DAYS = 90
ROOT = Path(__file__).resolve().parent.parent
FEATURES = ROOT / "features"


def front_matter_value(text: str, key: str):
    match = re.search(rf"^{key}:\s*([^\n#]+)", text, re.MULTILINE)
    return match.group(1).strip() if match else None


def check_feature(folder: Path, tests_dir: Path | None) -> list[str]:
    errors: list[str] = []
    name = folder.name

    for filename in REQUIRED:
        if not (folder / filename).is_file():
            errors.append(f"{name}: missing {filename}")

    spec = folder / "spec.md"
    if spec.is_file():
        text = spec.read_text(encoding="utf-8")
        reviewed = front_matter_value(text, "last_reviewed")
        try:
            age = (dt.date.today() - dt.date.fromisoformat(reviewed)).days
            if age > MAX_AGE_DAYS:
                errors.append(f"{name}: spec.md last_reviewed is {age} days old (max {MAX_AGE_DAYS})")
        except (TypeError, ValueError):
            errors.append(f"{name}: spec.md needs last_reviewed: YYYY-MM-DD")
        status = front_matter_value(text, "status")
        if status and status != "draft" and re.search(r"<[a-z][^>\n]*>", text):
            errors.append(f"{name}: spec.md still has <placeholders> but status is '{status}'")

    feature_file = folder / "acceptance.feature"
    tags: list[str] = []
    if feature_file.is_file():
        lines = feature_file.read_text(encoding="utf-8").splitlines()
        scenarios = 0
        for index, line in enumerate(lines):
            if line.strip().startswith("Scenario"):
                scenarios += 1
                previous = lines[index - 1] if index else ""
                found = re.findall(r"@AC-\d{3}", previous)
                if not found:
                    errors.append(f"{name}: scenario on line {index + 1} has no @AC-nnn tag")
                tags.extend(found)
        if scenarios == 0:
            errors.append(f"{name}: acceptance.feature has no scenarios")
        duplicates = {t for t in tags if tags.count(t) > 1}
        for tag in sorted(duplicates):
            errors.append(f"{name}: duplicate tag {tag}")

    if tests_dir and tags:
        corpus = "\n".join(
            p.read_text(encoding="utf-8", errors="ignore")
            for p in tests_dir.rglob("*")
            if p.is_file()
        )
        for tag in tags:
            if tag not in corpus:
                errors.append(f"{name}: {tag} has no test in {tests_dir}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tests-dir", type=Path, help="directory of tests that must reference every @AC tag")
    parser.add_argument("--feature", help="only check this feature folder")
    args = parser.parse_args()

    folders = sorted(
        p for p in FEATURES.iterdir()
        if p.is_dir() and not p.name.startswith("_")
        and (args.feature is None or p.name == args.feature)
    )
    if not folders:
        print("No features to check.")
        return 0

    all_errors: list[str] = []
    for folder in folders:
        all_errors.extend(check_feature(folder, args.tests_dir))

    if all_errors:
        print("Context check FAILED:")
        for error in all_errors:
            print(f"  - {error}")
        return 1
    print(f"Context check passed for {len(folders)} feature(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
