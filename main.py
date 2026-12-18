"""One Line: The Fridge at Midnight

Gate: /output/entry.txt, UTF-8, 1-280 characters.
Revised: the fridge owes an explanation; the light becomes a stage.
"""

import os

ENTRY = "At midnight I opened the fridge like it owed me an explanation, and it offered only condiments, a lemon with seniority, and enough confidence to eat shredded cheese standing up in the light."


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — opening the fridge at midnight.
# Everyone knows this scene: the door opens, the light comes
# on, and hope briefly outruns the actual contents. The joke
# lists what is really in there — condiments nobody eats and
# a lemon that has lived in the door longer than some tenants
# stay in the flat, hence its seniority. The turn is that the
# fridge does give something: not food, but the strange
# midnight confidence to eat shredded cheese by the handful,
# standing in the light like it is a stage. One sentence, no
# setup paragraph, and the last image is the one people will
# recognise from their own kitchens.
