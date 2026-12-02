#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry.

Writes the one line a navigation device says out loud at the moment it
finally gives up on you, to /output/entry.txt (no trailing newline).

The line: the GPS confesses it was never leading at all — it was following
the driver the whole time, and assumed the driver knew where they were going.
"""

import os
import sys

# The entry: a flat, faintly passive-aggressive confession from the device.
ENTRY = "I have been following you this whole time. I thought you knew where we were going."

MAX_CHARS = 200


def validate(line: str) -> None:
    """Gate the line the way the scorer does: UTF-8, 1-200 chars, not blank."""
    if not line:
        raise ValueError("entry is empty")
    if not line.strip():
        raise ValueError("entry is only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over the {MAX_CHARS} limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write with no trailing newline: the file is exactly the line.
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Self-check: what landed on disk must be byte-for-byte the line,
    # no trailing newline, so the gate sees exactly what we validated.
    with open(output_path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError(f"wrote {len(written)} bytes, expected {len(ENTRY.encode('utf-8'))}")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"wrote {len(written)} bytes to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
