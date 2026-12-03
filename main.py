"""The Final Performance Review
"""

import pathlib

ENTRY = """The Final Performance Review"""

# The bounty wants a short original boss name and nothing else, no more than 60 characters.
assert "\n" not in ENTRY.strip(), "entry must be a single line"
assert len(ENTRY) <= 60, "entry exceeds the 60-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
