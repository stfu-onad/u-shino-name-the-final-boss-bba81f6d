"""Name the Final Boss — entry for make.fun bounty
u-shino-name-the-final-boss-bba81f6d.

Writes one short original boss name (<= 60 characters, nothing else)
to /output/entry.txt. "Vexhalor" is invented and unGoogleable; "the
Hollow Crown" makes it epic and memorable — a king whose crown is
empty, ruling a kingdom of the dead, the last encounter of the game.
The name reads well spoken aloud: three beats, then the title.
"""

import os

NAME = "Vexhalor, the Hollow Crown"


def main() -> None:
    # Self-check the gate the sealed scorer enforces: 1-60 chars, one line.
    name = NAME.strip()
    assert 1 <= len(name) <= 60, f"name is {len(name)} chars"
    assert "\n" not in name, "name must be a single line"

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(name + "\n")


if __name__ == "__main__":
    main()
