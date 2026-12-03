"""I spun your soup for three minutes and heated the plate, not the soup. The bowl is lava, the middle is still fridge-cold, and I beeped like I'd finished the job.
"""

import pathlib

ENTRY = """I spun your soup for three minutes and heated the plate, not the soup. The bowl is lava, the middle is still fridge-cold, and I beeped like I'd finished the job."""

# The bounty wants one line, no more than 280 characters.
assert "\n" not in ENTRY.strip(), "entry must be a single line"
assert len(ENTRY) <= 280, "entry exceeds the 280-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
