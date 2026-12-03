"""SPF 50, garlic-free, dries matte under a cape. One bottle lasts 400 years — or a single sunrise, if you skip the second coat.
"""

import pathlib

ENTRY = """SPF 50, garlic-free, dries matte under a cape. One bottle lasts 400 years — or a single sunrise, if you skip the second coat."""

# The bounty wants one line, no more than 199 characters.
assert "\n" not in ENTRY.strip(), "entry must be a single line"
assert len(ENTRY) <= 199, "entry exceeds the 199-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
