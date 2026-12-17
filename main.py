#!/usr/bin/env python3
"""Write a short vanilla-coffee room scent recipe to entry.txt."""

import os
from pathlib import Path

TEXT = """Velvet Café Simmer Pot
In a pan mix: 750 ml water, 3 tbsp coarse dark coffee grounds, 1 tbsp dark brown sugar, 1 tsp cocoa powder, 1 cinnamon stick (8 cm), 3 cracked green cardamom pods, 2 orange-peel strips (5 cm, no pith), 1/8 tsp fine salt.
Heat to steaming, never a rolling boil, then lowest simmer, lid ajar. After 10 minutes stir in 2 tsp vanilla extract, added late so it stays round, not cooked away. Simmer 30-60 minutes, topping up with 100 ml hot water if the level falls by one-third.
Scent: espresso softened into vanilla cream, dark sugar and cocoa beneath, orange-cardamom brightness above, like a spiced café latte in a quiet hotel lounge: rich and warm, neither note shouting.
Room scent only: low heat, never unattended; do not drink or put on skin.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
