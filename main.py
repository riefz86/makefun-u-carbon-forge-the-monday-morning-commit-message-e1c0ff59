#!/usr/bin/env python3
"""Monday Morning Commit Message — make.fun entry.

Writes one single-sentence git commit message explaining why production
broke on Monday morning to /output/entry.txt (or output/entry.txt when
/output is not writable).
"""

import os

ENTRY = "fix: production broke Monday because Friday's deploy passed every test against a database decommissioned in March"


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
