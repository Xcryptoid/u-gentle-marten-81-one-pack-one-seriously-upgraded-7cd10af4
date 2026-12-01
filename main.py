"""Write the upgraded one-pack noodle recipe to /output/entry.txt.

Stdlib only. The recipe is one complete upgrade of a single pack of
instant noodles: miso-butter broth, bacon crisped in its own fat with
garlic, cabbage and mushrooms, a soft egg, and a chilli-crisp, lime and
sesame finish. Two variations and three tips included. The text must stay
inside the competition gate of 1 to 1000 UTF-8 characters.
"""

import os

ENTRY = """Miso Butter Noodle Bowl
Egg first: boil 1 egg 6 min, cool, peel, halve.
Boil 500 ml water. Add 1 pack instant noodles (keep the sachet); cook 2 min. Drain, saving 100 ml water.
Broth: melt 15 g butter on medium heat, stir in 1 tsp white miso and half the sachet, add the saved water, simmer 1 min.
Protein: crisp 2 chopped bacon rashers in a dry pan, 3 min on medium-high. Keep the fat; fry 1 sliced garlic clove in it for 30 seconds.
Veg: add 1 handful shredded cabbage and 4 sliced mushrooms to the same pan; cook 1 min.
Build: noodles in a bowl, pour over the broth, top with bacon, garlic, cabbage, mushrooms, egg, 1 tsp chilli crisp, 1 tsp lime juice, 1 tsp sesame oil and spring onion.
Variations: swap bacon for 80 g drained tinned tuna, or go veggie with 100 g tofu cubes fried golden.
Tips: (1) cook noodles 1 min under the pack time so they finish in the broth; (2) add lime and sesame oil last so the acid stays bright; (3) keep toppings on top, not stirred in, so nothing goes soggy."""

MIN_LEN = 1
MAX_LEN = 1000


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip("\n")
    n = len(text)
    if not MIN_LEN <= n <= MAX_LEN or not text.strip():
        raise SystemExit("entry length %d outside the 1-1000 gate" % n)
    # The judge scores a complete upgrade: broth boost, protein, vegetables,
    # egg, toppings, two variations and three tips. Refuse to write a text
    # that lost any of those sections to a later edit.
    required = ("Egg", "Broth:", "Protein:", "Veg:", "Build:",
                "Variations:", "Tips:")
    missing = [part for part in required if part not in text]
    if missing:
        raise SystemExit("entry missing sections: %s" % ", ".join(missing))
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote entry.txt: %d characters" % n)


if __name__ == "__main__":
    main()
