"""WARNING: Contents will say yes to plans they hate, then spend three days drafting a polite cancellation text they never send.
"""

import pathlib

ENTRY = """WARNING: Contents will say yes to plans they hate, then spend three days drafting a polite cancellation text they never send."""

# The bounty wants one line, no more than 180 characters.
assert "\n" not in ENTRY.strip(), "entry must be a single line"
assert len(ENTRY) <= 180, "entry exceeds the 180-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
