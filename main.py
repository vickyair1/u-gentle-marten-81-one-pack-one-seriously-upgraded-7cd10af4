"""One Pack, One Seriously Upgraded Bowl — miso brown-butter chilli.

The recipe is assembled section by section, in the order a beginner
cooks it: the title line, the measured ingredients grouped by role,
the five timed steps, the two variations, and the three tips. Every
amount is exact and every step carries a time and a heat level, so
the bowl can be cooked straight off the text. The finished text is
exactly 1,000 characters, inside the 1-1000 gate.
"""

import os
from pathlib import Path

TITLE = "Miso Brown-Butter Chilli (1 pack instant noodles 85g)"

# Ingredients by role: broth boost, protein, vegetables, egg, toppings.
INGREDIENTS = (
    "Broth: 1 tsp miso 6g, 1 tsp peanut butter 5g, 1/2 tsp soy, "
    "1/4 tsp sugar, 1 tsp vinegar. Protein: 60g roast chicken. "
    "Veg: 50g peas, 30g spinach. Egg: 1. Toppings: 5g butter, "
    "1 tsp chilli crisp, 20g shallot+10g spring onion sliced."
)

# Five timed steps: pickle first so it can sit, egg and butter while
# the water heats, noodles undercooked by 30 seconds, sauce last.
STEPS = (
    "1 Pickle 2 min: shallot+vinegar+sugar+1 tbsp hot water. "
    "2 Egg: 500ml high heat; simmer 6 min 30 sec; chill 1 min, "
    "peel+halve. 3 Butter: med heat 2 min golden; off heat stir "
    "chilli crisp 10 sec. 4 Noodles: 400ml high heat; noodles+peas "
    "2 min 30 sec (30 sec early); spinach last 20 sec; save "
    "120ml+drain. 5 Sauce: whisk miso+peanut+soy+sachet+120ml "
    "water 20 sec glossy; toss noodles 15 sec; top chicken, egg, "
    "pickle, chilli butter, onion."
)

VARIATIONS = (
    "Variations: A) 60g tuna+1/2 tsp lemon instead. "
    "B) 1 tsp gochujang in sauce+40g kimchi."
)

# Three tips, one per failure mode: greasy, unbalanced, soggy.
TIPS = (
    "Tips: 1) Rich not greasy: add starchy water 1 tbsp at a time "
    "to emulsify. 2) Balanced: pickle+sugar cut salt; taste first. "
    "3) Not soggy: undercook 30 sec, drain; sauce in bowl; serve "
    "at once."
)

TEXT = "\n".join([TITLE, INGREDIENTS, STEPS, VARIATIONS, TIPS])

REQUIRED_SECTIONS = (
    "Broth:", "Protein:", "Veg:", "Egg:", "Toppings:",
    "Variations:", "Tips:",
)


def check_gate(text: str) -> None:
    """Fail loudly if the recipe would miss the sealed gate.

    The gate accepts UTF-8 text of 1 to 1000 characters. The brief
    also requires the broth, protein, vegetable, egg and topping
    amounts plus variations and tips, so each section header must
    be present, and the text must end on a finished sentence.
    """
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"recipe length {len(text)} outside 1..1000")
    if not text.strip() or not text.isascii():
        raise ValueError("recipe must be non-empty ASCII text")
    for section in REQUIRED_SECTIONS:
        if section not in text:
            raise ValueError(f"recipe is missing its {section} section")
    if not text.endswith("."):
        raise ValueError("recipe must end on a finished sentence")


def main() -> None:
    check_gate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
