"""Write the entry text for "One Pack, One Seriously Upgraded Bowl".

The program writes one fixed text to entry.txt inside the output
directory named by the MAKEFUN_OUTPUT_DIR environment variable
(default /output). It is deterministic: every run writes the same
bytes. Standard library only, no network.
"""

import os
import sys
from pathlib import Path

TEXT = """Turn your instant noodles into a proper bowl. Start with the seasoning packet, but ditch half the water and add a spoon of peanut butter and a splash of soy sauce for a salty, nutty broth. Toss in a soft-boiled egg, a handful of spinach wilted right in the pot, and sliced scallions. Finish with chili crisp and a squeeze of lime. Twenty extra seconds of work, and it eats like something you'd actually order."""


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(TEXT, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
