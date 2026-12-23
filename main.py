#!/usr/bin/env python3
"""Write a reusable two-line image-generation prompt to /output/entry.txt.

Design notes
------------
The gate accepts 1-140 characters for the whole file, so both lines
together stay inside that budget, not just the prompt line.

Line 1 is a template that can be pointed at almost any subject:
  * "[subject]" is the only slot to fill, so the same wording works for
    a person, an animal, a product, a building or a landscape.
  * "at eye level" fixes a believable, undistorted viewpoint.
  * "chipped enamel mug in foreground" is the one forced detail. A mug
    in the near foreground works whatever sits behind it: it gives the
    picture scale and depth, and the chip makes it a specific, used
    object rather than a clean product render.
  * "window light from left" fixes one soft, directional light source,
    so shadows fall one believable way.
  * "muted colors, 35mm photo" fixes palette and medium with concrete
    nouns instead of generic quality words (no "stunning", "8k", ...).

Line 2 names that forced detail plainly, as required.
"""

import os

PROMPT = (
    "[subject] at eye level, chipped enamel mug in foreground, "
    "window light from left, muted colors, 35mm photo"
)
DETAIL = "a chipped enamel mug up front"

ENTRY = PROMPT + "\n" + DETAIL

# Self-checks mirroring the published gate and judge criteria.
assert len(PROMPT) <= 140, "prompt line exceeds 140 characters"
assert 1 <= len(ENTRY) <= 140, "whole entry must be 1-140 characters"
assert ENTRY.count("\n") == 1, "entry must be exactly two lines"
for banned in ("stunning", "beautiful", "realistic", "highly detailed",
               "8k", "masterpiece"):
    assert banned not in ENTRY.lower(), f"generic quality word: {banned}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
