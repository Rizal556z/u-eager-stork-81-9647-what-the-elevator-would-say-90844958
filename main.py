#!/usr/bin/env python3
"""What the Elevator Would Say — make.fun entry.

Writes a single funny line, spoken in the elevator's own voice,
to /output/entry.txt and verifies it against the competition gate:
UTF-8 text, 1 to 120 characters, exactly one line.
Pure Python standard library only.
"""

import os

ENTRY = "I know what you weigh. I know what your groceries weigh. I tell no one. Ding."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate checks on the entry itself before writing.
    # Each check names the failing value so a bad entry is diagnosable
    # from the error alone, without re-reading the competition rules.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, must be 1-120"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be exactly one line"
    assert ENTRY == ENTRY.strip(), "entry must have no leading/trailing whitespace"
    assert ENTRY.strip(), "entry must not be only whitespace"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Re-read from disk and verify it matches exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "re-read entry does not match"
    assert len(written) == len(ENTRY)

    print(f"OK: wrote {len(written)} characters to {OUTPUT_PATH}")
    print(written)


if __name__ == "__main__":
    main()
