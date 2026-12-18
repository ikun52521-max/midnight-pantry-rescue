"""Midnight Pantry Rescue Recipe Card: writes /output/entry.txt."""

import os

CARD = """CRISPY CHICKPEA PEANUT-CHILI NOODLES (serves 1, 15 min)
INGREDIENTS
100 g spaghetti/instant noodles; 120 g tinned chickpeas, drained,
patted bone-dry; 80 g frozen peas; 1 tbsp oil; salt
Sauce 2:1:1 = 2 tbsp peanut butter : 1 tbsp soy : 1 tbsp hot water,
plus 1 tsp sugar, 1 tsp vinegar/lime, 1-2 tsp chili crisp/hot sauce,
1/2 tsp each garlic powder, smoked paprika
METHOD
1. Boil noodles 1 min shy of packet time; peas in for last 60 sec.
Save 120 ml cooking water; drain.
2. Oil, medium-high pan: chickpeas one layer, salted, untouched
3 min until golden beneath. Garlic + paprika in; fry 1 min.
3. Whisk sauce; stir in noodle water 1 tbsp at a time (3-4 tbsp)
till it pours like cream.
4. Off heat: noodles + peas into pan, sauce over, toss 30 sec
till glossy; vinegar last, for brightness.
5. Bowl up, chickpeas on top.
PRO TIP: Dry chickpeas + no stirring = crunch; wet ones steam.
No chickpeas? Fried egg or tinned tuna at step 4.
"""

def main() -> None:
    text = CARD.strip() + "\n"
    assert 600 <= len(text) <= 950, f"card length {len(text)} out of range"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        pass  # /output may be unwritable locally; still print the card.
    print(text, end="")
    print(f"[{len(text)} characters]")

if __name__ == "__main__":
    main()
