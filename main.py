"""Placard from 3026: a museum wall card explaining a 2026 household object.

Writes exactly one deadpan, single-sentence wall card to /output/entry.txt.
"""

import os

ENTRY = (
    "Remote control, 2026: a plastic wand for changing the television from "
    "the sofa; its batteries were always dying, and it spent most of its "
    "life lost between the cushions."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
