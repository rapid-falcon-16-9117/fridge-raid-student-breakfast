#!/usr/bin/env python3
"""Write the Fridge Raid Breakfast entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

ENTRY = """THE 9AM FOLD-OVER
Breakfast that eats like a takeaway, about 60p.

Serves 1 | 10 minutes | about 31 g protein

You need:
- 2 eggs
- 1 large flour tortilla wrap
- 40 g grated mature Cheddar
- 100 g baked beans (about 4 spoonfuls)
- A handful of baby spinach (about 20 g)
- 1 tsp butter or oil
- Salt, pepper, chilli flakes

1. Warm the beans: microwave 1 minute, or heat in the pan and tip into a bowl.
2. Melt the butter in the pan over medium heat. Crack in the eggs with a pinch of salt and scramble gently for 2 minutes, until just set and glossy.
3. Scatter the Cheddar over the eggs, let it melt for 30 seconds, then fold in the spinach until it just wilts.
4. Warm the wrap in the dry pan, 20 seconds a side.
5. Spoon the beans down the middle, top with the cheesy eggs, season, fold in the sides and roll up.

Eat it over the plate -- it drips a little, and that is the point.

Protein: eggs 12 + Cheddar 10 + beans 5 + wrap 4 = about 31 g.
"""


def main() -> None:
    # Gate: entry must be 1-1000 UTF-8 chars, not only whitespace.
    n = len(ENTRY)
    assert 1 <= n <= 1000, f"entry is {n} chars, outside 1-1000"
    assert ENTRY.strip(), "entry is only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
