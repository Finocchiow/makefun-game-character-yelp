#!/usr/bin/env python3
"""Entry for: Your Game Character's One-Line Yelp Review of How You Play.

Writes one Yelp-style review to entry.txt, from the character's
side of the screen. The scene is specific: the player saved 47
times outside the boss door, dressed the character for a wedding,
then never went in. The payoff is the bouquet still being held
since Tuesday, which makes the complaint feel ongoing rather
than finished. Team peer review picked this scene over two
alternatives for its single concrete image and exact number.
"""

import os
from pathlib import Path

LINE = (
    "★☆☆☆☆ He saved 47 times outside the boss door, dressed me "
    "for a wedding, then never went in; still holding this "
    "bouquet since Tuesday."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"entry must be at most 160 characters, got {len(LINE)}"
    assert LINE.startswith("★☆☆☆☆ "), "review must open with its one-star rating"
    assert "47" in LINE, "the exact save count is the concrete detail"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"entry.txt written ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
