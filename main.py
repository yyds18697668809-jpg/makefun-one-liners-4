"""One Pound, One Perfect Banana Cake. Makes 1 loaf.
"""

import pathlib

ENTRY = """One Pound, One Perfect Banana Cake. Makes 1 loaf.
450 g each: plain flour, unsalted butter, caster sugar, eggs (about 8), very ripe bananas, mashed. Plus 2 tsp baking powder, 1 tsp bicarb, 1 tsp vanilla, 1/2 tsp salt.
1. Heat oven to 170°C fan. Butter a 900 g loaf tin, line the base. Cream butter and sugar 4 min till pale.
2. Beat eggs in one at a time, then vanilla. Fold in mashed banana — black-spotted, never yellow.
3. Sift flour, baking powder, bicarb, salt; fold in thirds, 12 strokes each. No beating: it bakes tough.
4. Pour in, level, bake 60–70 min; skewer comes out with moist crumbs, never wet batter. Cool 15 min in tin, then on a rack.
Variations: (a) Fold in 100 g dark chocolate chips + 1 tsp cinnamon. (b) Swap 100 g flour for 100 g chopped toasted walnuts.
Tips: 1. Bananas must be black-spotted: underripe ones taste of nothing. 2. Skewer test: moist crumbs mean done, wet batter means 10 more min. 3. Cool fully before slicing, or the crumb tears and the middle sinks."""

# The bounty wants one complete recipe, no more than 1000 characters.
assert len(ENTRY) <= 1000, "entry exceeds the 1000-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
