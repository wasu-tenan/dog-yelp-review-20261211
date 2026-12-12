"""Write this dog's one-line Yelp review of living with Lena.

The review is pinned to one household from the first clause: a named
owner, an exact shelf, and a tub of cheese labelled KALE. The joke runs
on dog logic -- a label cannot fool a nose -- and the verdict is the
thing the reviewer keeps coming back for: belly rubs from the suspect.
"""

import os
from pathlib import Path

REVIEW = (
    "4 stars: Lena hides cheese in a tub marked KALE, 2nd shelf, "
    "like I can't smell a lie. Caught daily. "
    "Belly rubs from the suspect. Rebooking."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
