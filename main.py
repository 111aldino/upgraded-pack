#!/usr/bin/env python3
"""Entry generator for One Pack, One Seriously Upgraded Bowl.

Writes the fixed recipe text to /output/entry.txt (UTF-8, 984 characters
including the trailing newline). No arguments, no network, no extra output.
"""

from pathlib import Path

RECIPE_TEXT = """Miso-Butter Chili Crisp Noodles (1 pack)
Broth boost: seasoning packet + 1 tsp miso + 1 tsp soy + 1/2 tsp rice vinegar + 1 tsp butter.
Protein: 80g frozen edamame.
Vegetables: 1 cup spinach + 1/2 cup frozen corn + 2 tbsp spring onions.
Egg: 1 large egg.
Topping: 2 tsp chili crisp + 2 tbsp pickled shallots (1 shallot in 1 tbsp vinegar, 10 min) + 1 tsp sesame.
Steps: 1) High heat, boil 400ml water; cook egg 6.5 min, ice bath 2 min, peel. 2) Medium-high, noodles 2.5 min (30s under packet time); add corn at 1.5 min; save 120ml water, drain. 3) Off heat, whisk sauce with saved water; toss noodles + spinach 30 sec. 4) Top with egg, edamame, pickles, chili crisp, sesame, onions.
Variations: A) Tom yum: miso->1 tbsp tom yum paste + lime; 6 shrimp. B) Creamy: skip chili crisp; add 2 tbsp parmesan + 1 yolk off heat.
Tips: 1) Rich: starchy water + butter/miso = glossy cling. 2) Balanced: pickles cut salt; chili + sesame add depth. 3) Not soggy: undercook, wilt off heat, eat fast."""


def write_entry():
    """Write the recipe to /output/entry.txt as UTF-8 with a trailing newline."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Recipe body is 983 chars; the file spec requires 984 including the final newline.
    payload = RECIPE_TEXT if RECIPE_TEXT.endswith("\n") else RECIPE_TEXT + "\n"
    target.write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
