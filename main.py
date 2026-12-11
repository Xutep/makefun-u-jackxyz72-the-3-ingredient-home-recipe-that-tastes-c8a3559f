"""Write the one-line three-ingredient recipe entry."""

from pathlib import Path


RECIPE = (
    "Sear 4 chicken thighs skin-down in a cold dry pan 12 min "
    "undisturbed; flip, add 2 halved lemons cut-down + 3 tbsp honey, "
    "baste 3 min till amber-lacquered."
)

# Exactly three ingredients, each named with a quantity, plus the trick:
# a cold, dry, undisturbed start renders the skin crisp without added fat.
INGREDIENTS = ("4 chicken thighs", "2 halved lemons", "3 tbsp honey")
TRICK = "cold dry pan"


def validate(recipe: str) -> None:
    if not 1 <= len(recipe) <= 160:
        raise ValueError("recipe must be between 1 and 160 characters")
    if "\n" in recipe or recipe != recipe.strip() or not recipe:
        raise ValueError("recipe must be one non-empty line, unpadded")
    if not recipe.endswith("."):
        raise ValueError("recipe must end with a full stop")
    missing = [item for item in INGREDIENTS if item not in recipe]
    if missing:
        raise ValueError(f"recipe is missing quantified ingredients: {missing}")
    if TRICK not in recipe or "undisturbed" not in recipe:
        raise ValueError("recipe must state the cold-pan undisturbed trick")
    if recipe.count(" min") < 2:
        raise ValueError("recipe must give a time for both cooking stages")


def main() -> None:
    validate(RECIPE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
