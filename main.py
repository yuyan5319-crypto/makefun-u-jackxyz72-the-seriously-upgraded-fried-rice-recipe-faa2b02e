#!/usr/bin/env python3
"""Golden-Crust Scallion-Oil Fried Rice.

Writes one complete, original fried rice recipe to /output/entry.txt.
The recipe is a single self-contained text: exact sauce, protein,
vegetable, egg and aromatic amounts; step-by-step cooking with times
and heat levels; two variation ideas; and three tips for grains that
stay separate, smoky and never soggy.
"""

import os

RECIPE = """GOLDEN-CRUST SCALLION-OIL FRIED RICE
Crust the rice golden, shatter it, gloss with smoky scallion oil.

SAUCE: 1 tbsp light soy, 1 tsp dark soy, 1 tsp oyster sauce, 1/2 tsp sugar, 1/2 tsp sesame oil, pinch white pepper.
BOWL: 2 cups cold day-old rice, 2 eggs, beaten, 100g diced char siu, 1/2 cup peas and carrot, 4 spring onions (whites/greens apart), 2 garlic cloves, 1 tsp grated ginger, 2 tbsp oil.

COOK, wok on highest heat: 1) 1 tbsp oil, egg in, 20 sec to ribbons, lift out. 2) Rest of oil; whites, garlic, ginger 30 sec. 3) Char siu, veg, toss 1 min. 4) Rice in, press flat, 90 sec till base crackles golden. 5) Sauce round the edge, toss hard 1 min to shatter the crust. 6) Egg, greens back, toss 30 sec. Serve.

VARY: Kimchi-crisp: 1/2 cup kimchi, 1 tsp gochujang in sauce. Garlic-butter prawn: 120g prawns, 1 tbsp butter to finish.

TIPS: Day-old rice only, warm rice clumps. Never crowd the pan; fry, don't steam. Sauce round the edge, not on top, so it caramelises, never soaks."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
