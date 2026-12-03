"""One star. Adulthood: paying $18.99 a month for a gym, then driving past it for $14 fries in the car you still owe $9,400 on.
"""

import pathlib

ENTRY = """One star. Adulthood: paying $18.99 a month for a gym, then driving past it for $14 fries in the car you still owe $9,400 on."""

# The bounty wants one sentence, no more than 160 characters.
assert "\n" not in ENTRY.strip(), "entry must be a single line"
assert len(ENTRY) <= 160, "entry exceeds the 160-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
