#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line — the git commit message for a Friday 5 PM
production hotfix — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR /
$OUTPUT_DIR when set, falling back to out/entry.txt locally).
"""

import os

ENTRY = "fix(checkout): revert Friday's 5 PM deploy; payments restored"


def validate(entry: str) -> None:
    """Enforce the harness gate: 1-100 chars, not only whitespace."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(entry) > 100:
        raise ValueError(f"entry is {len(entry)} chars, over the 100-char limit")


def main() -> None:
    validate(ENTRY)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(path)


if __name__ == "__main__":
    main()
