"""I lost the road 14 miles ago, outside Gary, Indiana. From here, drive until something looks familiar, then pretend that was the plan all along.
"""

import pathlib

ENTRY = """I lost the road 14 miles ago, outside Gary, Indiana. From here, drive until something looks familiar, then pretend that was the plan all along."""

# The bounty wants one line, the device speaking, no more than 200 characters.
assert "\n" not in ENTRY.strip(), "entry must be a single line"
assert len(ENTRY) <= 200, "entry exceeds the 200-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
