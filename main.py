#!/usr/bin/env python3
"""Name the Final Boss -- make.fun entry program.

This program outputs one invented name for a video game's final boss
and nothing else. It writes the name to a file called entry.txt inside
the directory named by the MAKEFUN_OUTPUT_DIR environment variable
(``/output`` when the variable is absent) and also prints it.

The name is a plain constant, so the program never touches the clock,
randomness, the network, or any input file: every run produces exactly
the same bytes and exits with status 0.
"""

import os
import sys

FINAL_BOSS_NAME = "Morvath, the Eater of Dawns"
OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, OUTPUT_NAME)
    with open(dest, "w", encoding="utf-8", newline="\n") as out:
        out.write(FINAL_BOSS_NAME + "\n")
    os.chmod(dest, 0o644)
    print(FINAL_BOSS_NAME)
    return 0


if __name__ == "__main__":
    sys.exit(main())
