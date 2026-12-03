"""I rang at 6:30. You hit me nine times. I'm not an alarm anymore. I'm a decoration.
"""

import pathlib

ENTRY = """I rang at 6:30. You hit me nine times. I'm not an alarm anymore. I'm a decoration."""

# The bounty wants one line, no more than 100 characters.
assert "\n" not in ENTRY.strip(), "entry must be a single line"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
