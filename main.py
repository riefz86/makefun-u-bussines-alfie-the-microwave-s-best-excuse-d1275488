#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

Writes one original one-line excuse from the microwave to
/output/entry.txt. The line is a single sentence, in the appliance's
own voice: the magnetron called in sick, the turntable never got the
memo, and the soup came back from its tour exactly as cold as it left.
"""

import os

ENTRY = (
    "My magnetron called in sick, but nobody told the turntable \u2014 "
    "so your soup got a full scenic tour of my interior and came back "
    "exactly as cold as it left."
)


MAX_CHARS = 280


def self_check(text: str) -> None:
    """Mirror the house gate: UTF-8, 1-280 chars, one line, not blank."""
    assert text, "entry is empty"
    assert text == text.strip(), "entry has leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over {MAX_CHARS}"
    assert text.strip(), "entry is only whitespace"


def main() -> None:
    self_check(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Round-trip verification: read back exactly what the grader will read.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "round-trip mismatch"
    self_check(written.rstrip("\n"))
    print(f"wrote {path}: {len(ENTRY)} characters, gate OK")


if __name__ == "__main__":
    main()
