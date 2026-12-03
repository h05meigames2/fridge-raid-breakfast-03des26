"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Bounty: u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6
Recipe: Golden Pan Scramble -- a 10-minute, high-protein breakfast a student
can cook from a basic fridge with one pan and a hob.

Writes the recipe text to /output/entry.txt and verifies the file content
matches the text byte-for-byte.
"""

from pathlib import Path

RECIPE = """Golden Pan Scramble -- 10-Minute Student Power Breakfast

Serves 1. Protein: ~34 g per serving. Time: 10 minutes. Cost: about $1. Gear: 1 pan, 1 hob.

Ingredients:
- 2 large eggs
- 1 slice wholemeal bread
- 100 g Greek yogurt
- 30 g grated cheddar
- 1 handful frozen spinach (about 40 g)
- 1 tsp butter or oil
- Salt, black pepper, pinch of paprika

Steps:
1. Melt the butter in a pan over medium heat; toast the bread in the pan until golden, then set aside.
2. Tip in the spinach and cook 1 minute until wilted and the water has gone.
3. Beat the eggs with salt and pepper, pour into the pan, and stir gently for 2 minutes until just set and creamy.
4. Take off the heat, fold in the cheddar until it melts, and dust with paprika.
5. Pile the scramble onto the toast, add the yogurt on the side, and eat while hot.
"""

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(RECIPE, encoding="utf-8")
    if OUTPUT_PATH.read_text(encoding="utf-8") != RECIPE:
        raise SystemExit("entry.txt does not match the recipe text")


if __name__ == "__main__":
    main()
