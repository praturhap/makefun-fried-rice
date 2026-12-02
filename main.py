#!/usr/bin/env python3
"""Write the winning fried rice recipe to /output/entry.txt.

The output is deterministic and the program uses only the Python standard library.
"""
import os

# The gate accepts only 1-1000 characters of non-blank UTF-8 text, so keep this under 1000.
RECIPE = """MISO BROWN-BUTTER FRIED RICE (serves 2)
Sauce: 1 tbsp white miso, 1 tbsp soy sauce, 1 tsp sugar, 1 tsp rice vinegar, 1 tbsp water. Stir smooth.
Melt 3 tbsp butter in a small pan on medium; swirl 3-4 min until foamy and hazelnut-brown. Stir in the sauce; it sizzles into a savoury caramel. Set aside.
Heat 1 tbsp neutral oil in a large pan on high until it shimmers. Sear 150g diced chicken thigh 4 min, barely moving. Add 1 cup corn and 3 sliced garlic cloves; char 2 min. Push aside, scramble 2 beaten eggs 30 sec.
Add 3 cups (500g) cold day-old rice. Press flat 1 min, toss, repeat for 4 min until grains jump. Pour in the miso butter, toss 1 min. Off heat: 3 sliced spring onions, 1 tbsp chilli crisp.
Variations: 200g mushrooms and 1/2 cup kimchi for chicken; or top with a jammy egg and torn nori.
Tips: 1) Separate: use fridge-cold rice, rubbing clumps apart first. 2) Smoky: preheat the pan until just smoking; never crowd it. 3) Never soggy: sauce is mostly fat, so grains fry, not steam.
"""


def write(text):
    for d in ("/output", "output"):
        try:
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            return os.path.join(d, "entry.txt")
        except OSError:
            continue
    return None


def main():
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000 and text.strip(), "entry must be 1-1000 chars"
    print(write(text), len(text))


if __name__ == "__main__":
    main()
