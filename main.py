"""Write one cold brew concentrate recipe to /output/entry.txt."""

import os

RECIPE = (
    "120g coffee, coarse as sea salt, + 600g cold water in a jar. "
    "Stir once, cover, steep 12h. Strain through paper, never press: "
    "pressing pulls bitter fines. Dilute 1:2 over ice."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
