# SPDX-License-Identifier: MIT
"""Midnight Toast Recipe: Caramel-Crunch Honey Butter Toast.

A tiny deterministic program: it writes one short toast recipe —
a single slice of bread plus four ordinary pantry ingredients —
to /output/entry.txt. No network, no dependencies, no randomness.
"""

import os

# The recipe: one slice of bread, four pantry ingredients
# (salted butter, honey, ground cinnamon, brown sugar), and one
# clever twist — fry it butter-side down so the sugar crackles
# into golden caramel in the pan.
RECIPE = (
    "Midnight Caramel-Crunch Honey Butter Toast: Take 1 slice of thick "
    "white bread. Spread salted butter generously on one side, drizzle "
    "honey over it, then dust with ground cinnamon and a pinch of brown "
    "sugar. Fry butter-side down in a dry pan over medium heat for "
    "2 minutes, until the sugar crackles into golden caramel. Flip and "
    "toast the bare side for 30 seconds, then drizzle with a little more "
    "honey. Crunchy, buttery, warm — five minutes from craving to first bite."
)

# Contest limits: 1 bread + at most 4 pantry ingredients, short recipe.
PANTRY_INGREDIENTS = ("salted butter", "honey", "ground cinnamon", "brown sugar")
MAX_CHARS = 500


def verify_recipe() -> None:
    """Guard the contest rules before anything is written."""
    if len(RECIPE) > MAX_CHARS:
        raise ValueError(f"recipe is {len(RECIPE)} chars, over the {MAX_CHARS} limit")
    missing = [item for item in PANTRY_INGREDIENTS if item not in RECIPE.lower()]
    if missing:
        raise ValueError(f"recipe is missing pantry ingredient(s): {', '.join(missing)}")


def main() -> None:
    verify_recipe()
    output_path = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Confirm the file on disk is exactly the recipe we intended to write.
    with open(output_path, "r", encoding="utf-8") as f:
        if f.read() != RECIPE:
            raise ValueError("written entry does not match the recipe")


if __name__ == "__main__":
    main()
