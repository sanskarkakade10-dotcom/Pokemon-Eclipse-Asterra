#!/usr/bin/env python3
"""
Generate directory stubs and style notes for original Asterra character sprites.

Character sprites must be newly designed. Do not reuse FireRed assets.
See data/characters/character_sprite_specs.json and docs/SPRITES_AND_ASSETS.md.
"""

import json
from pathlib import Path

SPEC = Path("data/characters/character_sprite_specs.json")
OUT = Path("graphics/characters")

def main():
    if not SPEC.exists():
        print("Spec file missing")
        return
    specs = json.loads(SPEC.read_text())
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "README.md").write_text(
        "# Original Character Sprites\n\n"
        "All sprites in this tree must be original designs.\n"
        "Do not copy or closely imitate FireRed/LeafGreen character art.\n\n"
        f"Style: {specs.get('style_notes', '')}\n"
    )
    print(f"Stubbed {OUT}")
    print("Create front/back/overworld variants per character in the spec.")

if __name__ == "__main__":
    main()
