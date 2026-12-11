"""Write the one-line three-ingredient recipe entry."""

from pathlib import Path


RECIPE = (
    "Sear 4 chicken thighs skin-down 12 min undisturbed, add 2 halved "
    "lemons cut-side down + 3 tbsp honey; glaze in pan juices till "
    "lacquered, bitter-sweet, crisp."
)


def main() -> None:
    if not 1 <= len(RECIPE) <= 160:
        raise ValueError("recipe must be between 1 and 160 characters")
    if "\n" in RECIPE or not RECIPE.strip():
        raise ValueError("recipe must be one non-empty line")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
