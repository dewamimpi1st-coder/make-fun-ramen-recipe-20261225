"""One-line ramen recipe for the make.fun bounty.

The bowl: a pork-ginger broth thickened with miso and tahini,
chilli bean paste for heat, and the Hokkaido-style pairing of
sweetcorn and butter on top. The trick is the last stir of
starchy noodle water, which makes the broth cling to the
noodles instead of sliding off them.
"""

from pathlib import Path

RECIPE = (
    "Simmer pork-ginger broth, whisk in 2 tbsp miso, tahini and "
    "chilli bean paste, boil noodles 3 minutes, top with sweetcorn, "
    "butter, soft egg and scallions, then stir in noodle water so "
    "broth clings."
)

MAX_CHARS = 200
OUTPUT = Path("/output/entry.txt")


def check_recipe(line):
    if not line.strip():
        raise ValueError("the recipe must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"recipe is {len(line)} chars, over the {MAX_CHARS} cap")
    if "\n" in line:
        raise ValueError("the recipe must stay on one line")
    if not line.endswith("."):
        raise ValueError("the recipe must be one complete sentence")
    lowered = line.lower()
    for part in ("broth", "noodles", "miso", "egg", "noodle water"):
        if part not in lowered:
            raise ValueError(f"the recipe is missing its {part}")


def main():
    check_recipe(RECIPE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
