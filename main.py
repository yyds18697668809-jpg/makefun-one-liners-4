"""Midnight Toast: Salted Honey-Cinnamon.
"""

import pathlib

ENTRY = """Midnight Toast: Salted Honey-Cinnamon.
1 thick slice sourdough, 1 tbsp salted butter, 1 tbsp honey, 1/4 tsp cinnamon, 1 pinch flaky sea salt.
1. Toast the sourdough until deep golden, about 2 minutes; it should sound hollow when tapped.
2. Butter it while hot, then toast 30 seconds more, until the butter browns at the edges and smells nutty.
3. Drizzle the honey in slow zigzags, dust with cinnamon, finish with the flaky salt.
The salt makes the honey taste like caramel. Four ingredients, three minutes, and it tastes like the café charges $6 for it."""

# The bounty wants one short toast recipe, no more than 600 characters.
assert len(ENTRY) <= 600, "entry exceeds the 600-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
