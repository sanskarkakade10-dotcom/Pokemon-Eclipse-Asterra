#!/usr/bin/env python3
"""
Generate tileset conversion pipeline notes and gbagfx script stubs for Asterra maps.
Produces a checklist and example conversion commands for placeholder-to-GBA tilesets.
"""
import json
from pathlib import Path

def generate_pipeline(headers_path="data/maps/asterra_map_headers.json",
                      output_path="docs/tileset_pipeline_notes.md"):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(headers_path) as f:
        data = json.load(f)

    tilesets = set()
    notes = ["# Asterra Tileset Pipeline Notes\n", "Generated for gbagfx conversion of map tilesets.\n"]

    type_to_tileset = {
        "town": "town_general",
        "route": "route_general",
        "forest": "forest",
        "dungeon": "ruins_cave",
        "mountain": "mountain",
        "league": "league_interior",
        "endgame": "eclipse_core",
        "postgame": "postgame"
    }

    for m in data.get("maps", []):
        mtype = m.get("type", "route")
        ts = type_to_tileset.get(mtype, "generic")
        tilesets.add(ts)
        notes.append(f"## {m['id']} ({m.get('name')})\n- Type: {mtype}\n- Suggested tileset: {ts}\n- Notes: Convert 16x16 PNG tiles to .4bpp/.png via gbagfx; match pret tileset format.\n")

    notes.append("\n## Common Conversion Steps\n")
    notes.append("1. Create/edit PNG tilesets in graphics/tilesets/.\n")
    notes.append("2. Run: tools/gbagfx/gbagfx tileset.png tileset.4bpp\n")
    notes.append("3. Generate palette and secondary tiles as needed.\n")
    notes.append("4. Place in pret/pokefirered/data/tilesets/ and update map headers.\n")
    notes.append("5. Verify with map editor or CI build.\n")

    with open(output_path, "w") as f:
        f.writelines(notes)
    print(f"Tileset pipeline notes generated at {output_path} covering {len(tilesets)} unique tilesets.")

if __name__ == "__main__":
    generate_pipeline()
