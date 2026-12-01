#!/usr/bin/env python3
"""One Word Monday.

Writes exactly one word summing up Monday to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``), as the bounty
requires. The word is fixed: no randomness, no clock, no network, so
every run produces byte-identical output.

Entry (12 characters): Alarmageddon -- alarm plus Armageddon: the
Monday alarm clock as the end of the world, in a single word.
"""

import os

LINE = "Alarmageddon"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters, and the word
    # is judged exactly as written.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)  # readable by every user, as the grader collects it
    print(LINE)


if __name__ == "__main__":
    main()
