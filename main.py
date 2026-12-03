"""Seriously Upgraded Fried Rice.
"""

import pathlib

ENTRY = """Seriously Upgraded Fried Rice.
Sauce: 1 tbsp light soy, 1 tsp dark soy, 1 tsp oyster sauce, 1 tsp Shaoxing, 1/2 tsp sugar, 1/4 tsp white pepper. Protein: 150 g char siu, diced. Veg: 80 g frozen peas, 60 g diced carrot. Egg: 2 eggs, beaten. Aromatics: 3 spring onions, 2 garlic, 15 g ginger.
1. 400 g day-old rice, chilled; break clumps by hand. Heat wok on max 2 min till smoking.
2. 1 tbsp oil; fry pork 90 sec, push aside. Pour in egg, scramble 30 sec into ribbons.
3. 1 tbsp oil; garlic, ginger 20 sec; carrot 1 min, peas 30 sec. Add rice; press and toss 2 min till grains jump.
4. Pour sauce round the wok edge, not the rice; toss 60 sec till every grain glistens. Spring onions last, off heat.
Variations: (a) Swap pork for 150 g prawns, 60 sec a side. (b) Swap soy for 1 tbsp gochujang + 1 tsp honey.
Tips: 1. Cold day-old rice only — fresh rice steams into glue. 2. Sauce round the edge: it sears before it soaks. 3. Never crowd the wok; two batches, or the rice steams."""

# The bounty wants one complete recipe, no more than 1000 characters.
assert len(ENTRY) <= 1000, "entry exceeds the 1000-character cap"

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
