"""Blame the Robot: The Mince Pie Excuse-Off entry program.

Writes the one-line excuse (124 characters, inside the 160-character
gate) to /output/entry.txt when that directory exists, otherwise to
./entry.txt for local runs.
"""

import os

ENTRY = "My 6:58 Christmas-morning crumb scan found one pie, no witnesses, and everyone asleep, so I filed it under 'already tidied.'"


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
