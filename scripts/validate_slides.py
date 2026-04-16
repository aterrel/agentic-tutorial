#!/usr/bin/env python3
"""
validate_slides.py — Verify that required tutorial files exist.

Usage:
    python scripts/validate_slides.py

Exit codes:
    0 — all required files present
    1 — one or more required files missing
"""

import sys
from pathlib import Path

# Resolve repository root (parent of scripts/)
REPO_ROOT = Path(__file__).parent.parent

REQUIRED_FILES = [
    "index.html",
    "assets/css/custom.css",
    "examples/01-prompting/README.md",
    "examples/01-prompting/prompts/01-basic-ask.md",
    "examples/01-prompting/prompts/02-iterate.md",
    "examples/02-specification/README.md",
    "examples/02-specification/PROJECT.md.starter",
    "examples/02-specification/CLAUDE.md.starter",
    "examples/03-single-agent/README.md",
    "examples/03-single-agent/task.md",
    "examples/03-single-agent/starter-code/checklist_parser.py",
    "examples/03-single-agent/starter-code/test_checklist.py",
    "examples/04-multi-agent/README.md",
    "examples/04-multi-agent/CLAUDE.md",
    "examples/05-worktrees/README.md",
    "examples/05-worktrees/setup.sh",
]

REQUIRED_DIRS = [
    "examples/01-prompting",
    "examples/02-specification",
    "examples/03-single-agent",
    "examples/04-multi-agent",
    "examples/05-worktrees",
]


def main() -> int:
    errors: list[str] = []

    for rel_path in REQUIRED_DIRS:
        full_path = REPO_ROOT / rel_path
        if not full_path.is_dir():
            errors.append(f"MISSING DIR:  {rel_path}")

    for rel_path in REQUIRED_FILES:
        full_path = REPO_ROOT / rel_path
        if not full_path.exists():
            errors.append(f"MISSING FILE: {rel_path}")
        elif full_path.stat().st_size == 0:
            errors.append(f"EMPTY FILE:   {rel_path}")

    if errors:
        print("validate_slides.py: FAILED\n")
        for err in errors:
            print(f"  ✗ {err}")
        print(f"\n{len(errors)} issue(s) found.")
        return 1

    total = len(REQUIRED_FILES) + len(REQUIRED_DIRS)
    print(f"validate_slides.py: OK ({total} paths checked, all present)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
