"""Midnight Pantry Rescue Recipe Card: writes /output/entry.txt."""

import os

CARD = """CRISPY CHICKPEA PEANUT-CHILI NOODLES (serves 1, 15 min)
INGREDIENTS
100 g spaghetti/instant noodles; 120 g tinned chickpeas, drained,
patted bone-dry; 80 g frozen peas; 1 tbsp oil; salt
Sauce 2:1:1 = 2 tbsp peanut butter : 1 tbsp soy : 1 tbsp hot water,
plus 1 tsp sugar, 1 tsp vinegar/lime, 1-2 tsp chili crisp/hot sauce,
1/2 tsp each garlic, smoked paprika
METHOD
1. Boil noodles 1 min shy of packet time; peas in for last 60 sec.
Save 120 ml water; drain.
2. Oil, medium-high pan: chickpeas one layer, salted, untouched
3 min until golden beneath. Garlic + paprika in; fry 1 min.
3. Whisk sauce; stir in noodle water 1 tbsp at a time (3-4 tbsp)
till it pours like cream.
4. Off heat: noodles + peas into pan, sauce over, toss 30 sec
till glossy; vinegar last, for brightness.
5. Bowl up, chickpeas on top; eat now, while crisp.
PRO TIP: Dry chickpeas + no stirring = crunch, not steam.
No chickpeas? Fried egg or tinned tuna at step 4.
"""

def validate_card(text: str) -> None:
    """Fail loudly (not via assert, which -O strips) if the card drifts."""
    if not 600 <= len(text) <= 950:
        raise ValueError(f"card length {len(text)} outside 600-950")
    if text.count("\n") < 10:
        raise ValueError("card must stay multi-line")
    for marker in ("INGREDIENTS", "2:1:1", "METHOD", "PRO TIP"):
        if marker not in text:
            raise ValueError(f"card is missing {marker!r}")


def main() -> None:
    text = CARD.strip() + "\n"
    validate_card(text)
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
