"""I spent 40 minutes writing this excuse, and I still had to read it off my phone. The traffic was fine. I was the traffic.
"""

import pathlib

ENTRY = """I spent 40 minutes writing this excuse, and I still had to read it off my phone. The traffic was fine. I was the traffic."""

# The bounty wants one line, under 160 characters.
assert "\n" not in ENTRY.strip(), "entry must be a single line"
assert len(ENTRY) <= 159, "entry exceeds the 159-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
