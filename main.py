#!/usr/bin/env python3
"""make.fun bounty: One Line to Your Younger Self.

Writes exactly one line to <output_dir>/entry.txt: a single English
sentence, UTF-8, up to 200 characters, not only whitespace.
"""

import os

# The entry. One breath, addressed to a younger self.
# v2: dropped "recipe"/"same" (both explained the feeling); the closing
# clause now lands on the pot and on "still", which is the actual sting.
LINE = (
    "Learn Grandma's soup while she can still stand at the stove; "
    "at forty your pot will be right and it still won't taste like her."
)

MAX_CHARS = 200


def write_entry(output_dir, line=LINE):
    """Validate the line and write it as one newline-terminated line."""
    if not line or not line.strip():
        raise ValueError("line must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("line must be at most %d characters" % MAX_CHARS)

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line + "\n")
    return path


def main():
    """Write the entry to MAKEFUN_OUTPUT_DIR (default /output)."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = write_entry(output_dir)
    print("wrote %s (%d chars)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
