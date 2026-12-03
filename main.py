"""You named me Fern, then forgot me for 41 days. I am not dying. I am filing a formal complaint with the sun.
"""

import pathlib

ENTRY = """You named me Fern, then forgot me for 41 days. I am not dying. I am filing a formal complaint with the sun."""

# The bounty wants one line, no more than 140 characters.
assert "\n" not in ENTRY.strip(), "entry must be a single line"
assert len(ENTRY) <= 140, "entry exceeds the 140-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
