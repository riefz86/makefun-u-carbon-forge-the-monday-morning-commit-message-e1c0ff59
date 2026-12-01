#!/usr/bin/env python3
"""Monday Morning Commit Message — make.fun entry.

Writes one single-sentence git commit message explaining why production
broke on Monday morning to /output/entry.txt (or output/entry.txt when
/output is not writable).
"""

import os

ENTRY = "fix: production broke Monday because Friday's deploy passed every test against a database decommissioned in March"

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space, and a single sentence in commit-message voice.
assert 1 <= len(ENTRY) <= 200, "entry outside the sealed 1-200 char gate"
assert ENTRY.strip() == ENTRY and ENTRY.count(".") == 0, "entry must be one sentence"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
