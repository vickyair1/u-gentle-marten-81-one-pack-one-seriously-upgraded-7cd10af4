"""One Pack, One Seriously Upgraded Bowl: miso brown-butter chilli recipe.

Writes the recipe text (992 chars) to /output/entry.txt and prints it.
Deterministic, stdlib only. Gate: UTF-8 text, 1-1000 characters.
"""

TEXT = """Miso Brown-Butter Chilli (1 pack instant noodles 85g)
Broth: 1 tsp miso 6g, 1 tsp peanut butter 5g, 1/2 tsp soy, 1/4 tsp sugar, 1 tsp vinegar. Protein: 60g cooked chicken. Veg: 50g peas, 30g spinach. Egg: 1. Toppings: 5g butter, 1 tsp chilli crisp, 20g shallot+10g spring onion sliced.
1 Pickle 2 min: shallot+vinegar+sugar+1 tbsp hot water. 2 Egg: 500ml high heat; simmer 6 min 30 sec; chill 1 min, peel+halve. 3 Butter: med heat 2 min golden; off heat stir chilli crisp 10 sec. 4 Noodles: 400ml high heat; noodles+peas 2 min 30 sec (30 sec early); spinach last 20 sec; save 120ml+drain. 5 Sauce: whisk miso+peanut+soy+sachet+120ml water 20 sec glossy; toss noodles 15 sec; top chicken, egg, pickle, chilli butter, onion.
Variations: A) 60g tuna+1/2 tsp lemon instead. B) 1 tsp gochujang in sauce+40g kimchi.
Tips: 1) Rich not greasy: add starchy water 1 tbsp at a time to emulsify. 2) Balanced: pickle+sugar cut salt; taste first. 3) Not soggy: undercook 30 sec, drain; sauce in bowl; serve"""

OUTPUT_PATH = "/output/entry.txt"


REQUIRED_SECTIONS = ("Broth:", "Protein:", "Veg:", "Egg:", "Toppings:",
                     "Variations:", "Tips:")


def main():
    assert 1 <= len(TEXT) <= 1000, "text must be 1-1000 chars"
    assert TEXT.strip(), "text must not be only whitespace"
    for section in REQUIRED_SECTIONS:
        assert section in TEXT, f"recipe is missing its {section} section"
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
