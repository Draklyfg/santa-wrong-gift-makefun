#!/usr/bin/env python3
"""Write Santa's excuse for the wrong gift to entry.txt."""

import os
from pathlib import Path


# Final line: one sneeze, two swapped labels, dentures for the kid.
EXCUSE = (
    "Ho-ho-ho, sorry, kid! Blitzen sneezed on the labels, so your "
    "puppy's next door and you've got Grandma's dentures."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
