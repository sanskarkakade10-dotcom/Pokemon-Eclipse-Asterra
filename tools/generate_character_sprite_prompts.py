#!/usr/bin/env python3
"""
Generate detailed original character sprite concept prompts for Asterra.

Reads data/characters/character_sprite_specs.json (v2+) and writes prompts for:
  - player, Nova, Lyra
  - all Gym Leaders
  - Elite Four
  - Team Umbra ranks
  - priority named NPCs

All designs must be original — never reuse FireRed/LeafGreen characters.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPECS_PATH = ROOT / "data/characters/character_sprite_specs.json"
OUT_DIR = ROOT / "graphics/characters/prompts"

BASE_STYLE = (
    "Clean GBA-era pixel art, overworld 16x32-ish / battle portrait style, "
    "matching the official Asterra Region pixel map aesthetic. "
    "Distinct silhouette, region-appropriate clothing, limited palette, "
    "no FireRed/LeafGreen character reuse or close imitation. "
    "Competitive / scientific / regional identity."
)

def write_prompt(name: str, role: str, description: str):
    prompt = (
        f"{BASE_STYLE}\n\n"
        f"Character: {name}\n"
        f"Role: {role}\n"
        f"{description}\n\n"
        f"Provide: overworld (4 directions), front-facing battle, and back view.\n"
    )
    path = OUT_DIR / f"{name}.txt"
    path.write_text(prompt, encoding="utf-8")
    print(f"Wrote {path.relative_to(ROOT)}")

def main():
    if not SPECS_PATH.exists():
        print(f"Missing {SPECS_PATH}")
        return

    specs = json.loads(SPECS_PATH.read_text(encoding="utf-8"))
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    chars = specs.get("characters", {})

    for key in ("protagonist_male", "protagonist_female", "nova", "professor_lyra"):
        data = chars.get(key, {})
        if isinstance(data, dict) and "description" in data:
            write_prompt(data.get("sprite_id", key), data.get("role", key), data["description"])

    leaders = chars.get("gym_leaders", {})
    for key, data in leaders.items():
        if key == "note" or not isinstance(data, dict):
            continue
        desc = data.get("description", "")
        role = f"Gym Leader ({data.get('city', '')} / {data.get('type', '')})"
        write_prompt(data.get("sprite_id", f"gym_{key}"), role, desc)

    e4 = chars.get("elite_four", {})
    for key, data in e4.items():
        if not isinstance(data, dict):
            continue
        write_prompt(
            data.get("sprite_id", f"e4_{key}"),
            f"Elite Four ({data.get('theme', '')})",
            data.get("description", ""),
        )

    umbra = chars.get("team_umbra", {})
    for key, data in umbra.items():
        if not isinstance(data, dict):
            continue
        write_prompt(
            data.get("sprite_id", f"umbra_{key}"),
            f"Team Umbra {key}",
            data.get("description", ""),
        )

    npc = chars.get("npc_classes", {})
    for sid in npc.get("priority_named", []):
        write_prompt(
            sid,
            "Named NPC trainer",
            "Original Asterra-region NPC. Distinct class silhouette, no FireRed default reuse.",
        )

    (OUT_DIR / "README.md").write_text(
        "# Character Sprite Prompts\n\n"
        "Generated original design prompts for Asterra.\n"
        "Use with pixel-art tools or artists. **Do not use FireRed sprites.**\n\n"
        "Pipeline: `python3 tools/generate_character_sprite_prompts.py`\n",
        encoding="utf-8",
    )
    print(f"Prompts written under {OUT_DIR}")

if __name__ == "__main__":
    main()
