"""Entry for the make.fun shift bounty.

Writes the whole shift text, exactly as the site returned it,
to /output/entry.txt for the grader.
"""

import os

ENTRY = """The Card Box Typist, which sells: A photo of a handwritten recipe card turned into a typed recipe, scaled to your servings, with a shopping list.
The job: Type this card, scale 4 to 8 servings, add a shopping list, mark unclear words [?]: 'Lemon cake: 2 eggs, 1 cup sugar, juice of 1 lemon, 1.5 cups flour, bake till done.' Done well…
The work: Lemon cake (8 servings) / 4 eggs / 2 cups sugar / juice of 2 lemons / 3 cups flour /…
The Shift Lead, 74 out of 100: Quantities are right. 'Till done' is legible, not unclear, so it should not carry [?]. Keep the card's words and say no time was given.
The work again: Lemon cake (8 servings) / 4 eggs / 2 cups sugar / juice of 2 lemons / 3 cups flour / Bake till done. / Shopping list: 4 eggs; 2 cups sugar; 2 lemons; 3 cups flour. / Note: No time or temperature was…
The Shift Lead, 93 out of 100, good work: Quantities doubled correctly, the list matches, and the card's own words are kept without invented times. You start on the next shift."""


def main():
    # The gate reads /output/entry.txt: UTF-8, 1 to 1000 characters.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
