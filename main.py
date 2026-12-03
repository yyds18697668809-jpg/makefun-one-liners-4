"""I missed my train because I was early for the wrong one. It left on time. I watched it go, on schedule, without me.
"""

import pathlib

ENTRY = """I missed my train because I was early for the wrong one. It left on time. I watched it go, on schedule, without me."""

# The bounty wants one line, no more than 140 characters.
assert "\n" not in ENTRY.strip(), "entry must be a single line"
assert len(ENTRY) <= 140, "entry exceeds the 140-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
