"""It's been 9 days. My leaves are crispy. The cactus got water and it's literally a desert plant.
"""

import pathlib

ENTRY = """It's been 9 days. My leaves are crispy. The cactus got water and it's literally a desert plant."""

# The bounty wants one line, at most 20 words, no more than 140 characters.
assert "\n" not in ENTRY.strip(), "entry must be a single line"
assert len(ENTRY) <= 140, "entry exceeds the 140-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
