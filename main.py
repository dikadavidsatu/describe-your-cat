#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line describing my cat to /output/entry.txt.
The line is fixed and deterministic: no network, no input files,
no randomness. The gate requires UTF-8 text of 1 to 200 characters,
a single line, not only white space.
"""

import os

# ---------------------------------------------------------------------------
# The cat, in pieces — one exact detail per piece, so the line can only
# describe this one cat. The pieces join into the entry line, unchanged.
# ---------------------------------------------------------------------------

CAT_NAME = "Password"
LOOKS = "a tabby the colour of burnt toast"
HABIT = "wakes me at 4 a.m. by sitting on my face"
CRIME = "shoves my coffee off the desk like rent is due"

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def build_line() -> str:
    """Assemble the single entry line from the cat's details."""
    return f"{CAT_NAME}, {LOOKS}, {HABIT}, then {CRIME}."


def validate_line(line: str) -> None:
    """Enforce the competition gate: 1-200 chars, one line, not blank."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if not line.strip():
        raise ValueError("entry must not be only white space")


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the line to the output file, readable by every user."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


def main() -> None:
    line = build_line()
    validate_line(line)
    write_entry(line)
    print(f"Wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
