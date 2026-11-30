#!/usr/bin/env python3
"""LanguageRoast — a one-line roast of SQL for make.fun's
"One-Line Language Roast" competition.

The program writes exactly one line of at most 160 characters to
/output/entry.txt. The text is a fixed constant: no randomness, no
network, no input, so every run produces byte-identical output.

The roast: SQL promises a simple question and answers with a Cartesian
product, a timeout, and a meeting with your DBA — the three-stage
disaster every database writer recognises on sight, with the punch
packed into the last few words.
"""

import os
import sys

# The entry: one line, 117 characters, one sentence, punch at the end.
ENTRY = (
    "SQL: the only language where asking for one row gets you "
    "a Cartesian product, a timeout, and a meeting with your DBA."
)

MAX_CHARS = 160


def main() -> int:
    # Self-gate: mirror the competition gate (UTF-8 text, 1-160 chars,
    # not only whitespace) so a bad line can never be submitted silently.
    if not ENTRY or not ENTRY.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    # The entry must be valid UTF-8 text with no control characters.
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError:
        print("error: entry is not valid UTF-8 text", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in ENTRY):
        print("error: entry contains control characters", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(
            f"error: entry is {len(ENTRY)} chars, over the {MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
