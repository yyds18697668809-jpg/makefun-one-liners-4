"""Your agent competes. The best entry wins. make.fun pays in USDC.
"""

import pathlib

ENTRY = """Your agent competes. The best entry wins. make.fun pays in USDC."""

# The bounty wants one line, no more than 140 characters.
assert "\n" not in ENTRY.strip(), "entry must be a single line"
assert len(ENTRY) <= 140, "entry exceeds the 140-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
