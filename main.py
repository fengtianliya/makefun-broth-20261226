"""Offline entry for u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636."""
import os
from pathlib import Path

LINE = "Simmer 2 cups chicken stock with 3 ginger slices for 5 min, boil 4 oz fresh ramen in it for 2 min, stir in 1 tbsp miso off heat and top with scallions and a pat of butter rolled in toasted sesame."


def main():
    if not 1 <= len(LINE) <= 200 or not LINE.isprintable() or LINE.strip() != LINE:
        raise ValueError("Expected one printable line of at most 200 characters")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("Expected one sentence")
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
