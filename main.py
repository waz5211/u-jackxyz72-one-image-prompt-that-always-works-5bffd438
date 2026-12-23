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
  * "soft left window light" fixes one soft, directional light source,
    so shadows fall one believable way and highlights stay gentle.
  * "muted colors, 35mm photo" fixes palette and medium with concrete
    nouns instead of generic quality words (no "stunning", "8k", ...).

Line 2 names that forced detail plainly, as required.
"""

import os

PROMPT = (
    "[subject] at eye level, chipped enamel mug in foreground, "
    "soft left window light, muted colors, 35mm photo"
)
DETAIL = "a chipped enamel mug up front"

ENTRY = PROMPT + "\n" + DETAIL

# Self-checks mirroring the published gate and judge criteria.
assert len(PROMPT) <= 140, "prompt line exceeds 140 characters"
assert 1 <= len(ENTRY) <= 140, "whole entry must be 1-140 characters"
assert ENTRY.count("\n") == 1, "entry must be exactly two lines"
assert PROMPT.count("[subject]") == 1, "exactly one [subject] slot"
assert PROMPT.count("[") == PROMPT.count("]") == 1, "no other slots"
assert all(line.strip() == line and line for line in ENTRY.split("\n")), \
    "lines must be non-empty with no stray whitespace"
assert "chipped enamel mug" in PROMPT and "chipped enamel mug" in DETAIL, \
    "line 2 must name the forced detail used in line 1"
for banned in ("stunning", "beautiful", "realistic", "highly detailed",
               "8k", "masterpiece"):
    assert banned not in ENTRY.lower(), f"generic quality word: {banned}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
