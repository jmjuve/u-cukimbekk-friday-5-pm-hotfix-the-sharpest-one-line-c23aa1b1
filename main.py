#!/usr/bin/env python3
"""Friday 5 PM Hotfix - the sharpest one-line commit message.

This tiny program is the entry itself: it holds the one-line commit
message, checks it against the competition gate (1-100 characters,
a single line, not only whitespace), and writes it to the harness
output file so the entry can be scored.
"""

import os
import sys

# The entry: a Friday 5 PM production hotfix, in one commit subject.
# It says what broke (checkout) and that the fix is already in.
ENTRY = "fix(checkout): revert Friday's 5 PM deploy; payments restored"

# Gate limits from the bounty harness program/v1.
MIN_CHARS = 1
MAX_CHARS = 100


def validate(text: str) -> str:
    """Check `text` against the gate and return it unchanged if it passes.

    Raises ValueError with a plain explanation when the entry breaks
    any rule, so a bad entry never silently reaches the output file.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    return text


def output_path() -> str:
    """Pick where entry.txt goes.

    The harness sets MAKEFUN_OUTPUT_DIR (usually /output). When that
    directory is not writable - for example on a local run - fall back
    to the out/ folder next to this script, creating it if needed.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(chosen, exist_ok=True)
        probe = os.path.join(chosen, ".write-test")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return os.path.join(chosen, "entry.txt")
    except OSError:
        local = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "out"
        )
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main() -> int:
    """Validate the entry, write it, and report what was written."""
    message = validate(ENTRY)
    target = output_path()
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(message + "\n")
    print(message)
    print(f"({len(message)} characters -> {target})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
