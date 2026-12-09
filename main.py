#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line — the git commit message for a Friday 5 PM
production hotfix — to /output/entry.txt (or $OUTPUT_DIR/entry.txt when
set, falling back to out/entry.txt locally).
"""

import os

ENTRY = "fix(checkout): revert Friday's 5 PM deploy; payments restored"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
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
