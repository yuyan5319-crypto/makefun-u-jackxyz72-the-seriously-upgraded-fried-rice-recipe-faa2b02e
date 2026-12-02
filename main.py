#!/usr/bin/env python3
"""Golden-Crust Scallion-Oil Fried Rice.

Writes one complete, original fried rice recipe to /output/entry.txt.
The recipe is a single self-contained text: exact sauce, protein,
vegetable, egg and aromatic amounts; step-by-step cooking with times
and heat levels; two variation ideas; and three tips for grains that
stay separate, smoky and never soggy.
"""

import argparse
import os
import sys

REQUIRED_SECTIONS = ("SAUCE:", "BOWL:", "COOK,", "VARY:", "TIPS:")
EXPECTED_LENGTH = 992


def validate_recipe(text: str) -> list[str]:
    """Return a list of problems with the recipe text (empty = valid)."""
    problems: list[str] = []
    if len(text) != EXPECTED_LENGTH:
        problems.append(
            f"length {len(text)} != expected {EXPECTED_LENGTH} characters"
        )
    for section in REQUIRED_SECTIONS:
        if section not in text:
            problems.append(f"missing required section {section!r}")
    if not text.endswith("never soaks."):
        problems.append("recipe must end with the final tip sentence")
    if text != text.strip():
        problems.append("recipe has leading/trailing whitespace")
    return problems


def check_output(path: str) -> int:
    """Verify the file at path matches the recipe; 0 = OK, 1 = mismatch."""
    problems = validate_recipe(RECIPE)
    if problems:
        print("recipe validation failed:", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1
    try:
        with open(path, encoding="utf-8") as f:
            written = f.read()
    except FileNotFoundError:
        print(f"{path} does not exist yet; run without --check first", file=sys.stderr)
        return 1
    if written != RECIPE:
        print(f"{path} does not match the recipe ({len(written)} chars)", file=sys.stderr)
        return 1
    print(f"OK: {path} matches the recipe ({len(RECIPE)} characters)")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", default="/output/entry.txt",
        help="where to write the recipe (default: /output/entry.txt)",
    )
    parser.add_argument(
        "--check", action="store_true",
        help="only verify the existing output file matches the recipe",
    )
    args = parser.parse_args()

    problems = validate_recipe(RECIPE)
    if problems:
        print("recipe validation failed:", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        raise SystemExit(1)

    if args.check:
        raise SystemExit(check_output(args.output))

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(RECIPE)

    # Self-check: read back what was written and confirm it is byte-identical.
    with open(args.output, encoding="utf-8") as f:
        written = f.read()
    if written != RECIPE:
        print(f"self-check failed: {args.output} differs from recipe", file=sys.stderr)
        raise SystemExit(1)
    print(f"wrote {args.output} ({len(RECIPE)} characters, self-check passed)")


RECIPE = """GOLDEN-CRUST SCALLION-OIL FRIED RICE
Crust the rice golden, shatter it, gloss with smoky scallion oil.

SAUCE: 1 tbsp light soy, 1 tsp dark soy, 1 tsp oyster sauce, 1/2 tsp sugar, 1/2 tsp sesame oil, pinch white pepper.
BOWL: 2 cups cold day-old rice, 2 eggs, beaten, 100g diced char siu, 1/2 cup peas and carrot, 4 spring onions (whites/greens apart), 2 garlic cloves, 1 tsp grated ginger, 2 tbsp oil.

COOK, wok on highest heat: 1) 1 tbsp oil, egg in, 20 sec to ribbons, lift out. 2) Rest of oil; whites, garlic, ginger 30 sec. 3) Char siu, veg, toss 1 min. 4) Rice in, press flat, 90 sec till base crackles golden. 5) Sauce round the edge, toss hard 1 min to shatter the crust. 6) Egg, greens back, toss 30 sec. Serve.

VARY: Kimchi-crisp: 1/2 cup kimchi, 1 tsp gochujang in sauce. Garlic-butter prawn: 120g prawns, 1 tbsp butter to finish.

TIPS: Day-old rice only, warm rice clumps. Never crowd the pan; fry, don't steam. Sauce round the edge, not on top, so it caramelises, never soaks."""


if __name__ == "__main__":
    main()
