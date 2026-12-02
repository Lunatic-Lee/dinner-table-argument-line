#!/usr/bin/env python3
"""The Dinner Table Argument Line - make.fun entry.

Writes the one-line dinner table argument to /output/entry.txt (UTF-8).

The entry: Pineapple on pizza is not a crime; it is the only topping
brave enough to admit sweet and salty were married long before we
started arguing about it.
"""

import sys
from pathlib import Path

ENTRY = "Pineapple on pizza is not a crime; it is the only topping brave enough to admit sweet and salty were married long before we started arguing about it."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 180


def validate_entry(text):
    """Competition gate: the entry must be 1-180 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-180 chars, got %d" % len(text))
    # No leading/trailing whitespace: a stray space would silently change the entry.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    # An argument line is one complete sentence that takes a side.
    if not text.endswith("."):
        raise ValueError("argument must end with a full stop")
    if len(text.split()) < 5:
        raise ValueError("argument must be at least 5 words")
    # The argument only works if it names the topping at war.
    if "Pineapple" not in text:
        raise ValueError("argument must mention pineapple")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    path = write_entry(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
