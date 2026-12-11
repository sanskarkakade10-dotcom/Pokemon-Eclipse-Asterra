#!/usr/bin/env python3
"""
Generate detailed original character sprite concept prompts for Asterra.

Outputs text prompts suitable for pixel-art generation tools or artists.
All designs must be original — never reuse or closely imitate FireRed/LeafGreen characters.
Style matches the official Asterra Region pixel map aesthetic.
"""

import json
from pathlib import Path

SPECS_PATH = Path("data/characters/character_sprite_specs.json")
OUT_DIR = Path("graphics/characters/prompts")

BASE_STYLE = (
    "Clean GBA-era pixel art, 64x64 overworld / 80x80 front-facing style, "
    "matching the official Asterra Region pixel map aesthetic. "
    "Distinct silhouette, region-appropriate clothing, limited palette, "
    "no FireRed/LeafGreen character reuse or close imitation. "
    "Competitive / scientific / regional identity."
)

def main():
    if not SPECS_PATH.exists():
        print(f"Missing {SPECS_PATH}")
        return

    specs = json.loads(SPECS_PATH.read_text())
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    for name, data in specs.get("characters", {}).items():
        if isinstance(data, dict) and "description" in data:
            prompt = f"{BASE_STYLE}\n\nCharacter: {name}\nRole: {data.get('role', 'npc')}\n{data['description']}\n\nProvide overworld, front, and back variants."
            (OUT_DIR / f"{name}.txt").write_text(prompt)
            print(f"Wrote prompt for {name}")

    # Summary
    (OUT_DIR / "README.md").write_text(
        "# Character Sprite Prompts\n\n"
        "Generated original design prompts. Use these with pixel-art tools or artists.\n"
        "Do not use FireRed sprites.\n"
    )
    print(f"Prompts written to {OUT_DIR}")

if __name__ == "__main__":
    main()
