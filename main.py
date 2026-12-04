#!/usr/bin/env python3
"""Final-boss name entry for make.fun.

The entry is a single invented name for the last boss of a video game.
This program puts that name, on its own, into entry.txt under the
output folder the grader provides (MAKEFUN_OUTPUT_DIR, falling back
to a local ./output folder when the variable is absent), then echoes
the name on stdout.

Nothing varies between runs: the name is fixed, there is no clock or
random input, and the program never touches the network, so two runs
leave identical bytes behind and the process always exits zero.
"""

from os import environ
from pathlib import Path

NAME = "Morvath, the Eater of Dawns"


def entry_path() -> Path:
    """Return the entry.txt path inside the output folder, making it first."""
    out = environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    folder = Path(out)
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    """Write the boss name to entry.txt and print it."""
    target = entry_path()
    target.write_text(NAME + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(NAME)


main()
