#!/usr/bin/env python3
"""
Layout bridge: emit pret-oriented layout registration from Asterra blockmaps.

Does NOT produce binary layout.bin (requires tileset art + gbagfx).
Does produce machine-readable bridge files so geometry work is not reinvented:

  data/maps/layout_bridge/
    layouts.json     — width/height/id per map from blockmaps + headers
    MAP_LAYOUTS.md   — human checklist for binary conversion
    pret_hooks.md    — where to point pret map headers

Usage:
  python3 tools/generate_layout_bridge.py
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEADERS = ROOT / "data/maps/asterra_map_headers.json"
BLOCKMAP_DIR = ROOT / "data/maps/blockmaps/maps"
OUT = ROOT / "data/maps/layout_bridge"

DEFAULT_SIZES = {
    "town": (32, 24),
    "city": (40, 32),
    "route": (48, 24),
    "forest": (44, 36),
    "desert": (48, 32),
    "marsh": (44, 32),
    "cave": (40, 32),
    "mountain": (48, 40),
    "ruins": (32, 32),
    "island": (32, 24),
    "endgame": (48, 40),
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    headers = {}
    if HEADERS.exists():
        headers = json.loads(HEADERS.read_text(encoding="utf-8"))

    maps = headers.get("maps", {})
    layouts = []

    for map_id, info in sorted(maps.items()):
        mtype = info.get("type", "route")
        w, h = DEFAULT_SIZES.get(mtype, (40, 32))
        # Prefer blockmap file dimensions if present
        slug = map_id.replace("MAP_", "").lower()
        # try common filenames
        candidates = list(BLOCKMAP_DIR.glob(f"*{slug}*.json")) if BLOCKMAP_DIR.exists() else []
        if not candidates:
            # aster_haven style
            simple = slug.replace("_", "")
            candidates = list(BLOCKMAP_DIR.glob("*.json")) if BLOCKMAP_DIR.exists() else []
            candidates = [c for c in candidates if slug.split("_")[0] in c.stem]
        if candidates:
            try:
                bm = json.loads(candidates[0].read_text(encoding="utf-8"))
                w = bm.get("width", w)
                h = bm.get("height", h)
            except Exception:
                pass

        layouts.append({
            "id": map_id,
            "name": info.get("name", map_id),
            "type": mtype,
            "width": w,
            "height": h,
            "layout_const": map_id.replace("MAP_", "LAYOUT_"),
            "blockmap_source": candidates[0].name if candidates else None,
            "connections": info.get("connections", []),
        })

    (OUT / "layouts.json").write_text(json.dumps({
        "version": "5.0",
        "starting_map": headers.get("starting_map", "MAP_ASTER_HAVEN"),
        "layouts": layouts,
        "note": "Binary layout.bin not generated here. Use widths/heights with pret layout tools + tilesets.",
    }, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# MAP_LAYOUTS — binary conversion checklist\n",
        "Starting map: MAP_ASTER_HAVEN\n",
        "| Map ID | Name | W×H | Layout const | Blockmap |\n",
        "|--------|------|-----|--------------|----------|\n",
    ]
    for L in layouts:
        lines.append(
            f"| {L['id']} | {L['name']} | {L['width']}×{L['height']} | `{L['layout_const']}` | {L['blockmap_source'] or '—'} |\n"
        )
    lines.append(
        "\n## Binary steps\n"
        "1. Author/assign tilesets per zone (town, forest, desert, ice, eclipse).\n"
        "2. Convert blockmap grids → metatile maps.\n"
        "3. Run gbagfx / pret map build to produce layout.bin.\n"
        "4. Point each pret map.json header at LAYOUT_*.\n"
        "5. Rebuild ROM; verify warps from playable_layouts JSON.\n"
    )
    (OUT / "MAP_LAYOUTS.md").write_text("".join(lines), encoding="utf-8")

    (OUT / "pret_hooks.md").write_text(
        "# Pret hooks for Asterra layouts\n\n"
        "- Map names: already applied via `apply_asterra_overlay.sh` mapsec renames.\n"
        "- Geometry: replace Kanto layout references in pret map headers with LAYOUT_* from layouts.json.\n"
        "- Early path stubs: `data/maps/pret_stubs/` (Aster Haven cluster).\n"
        "- Registration: `data/maps/pret_map_registration.json`.\n"
        "- Until binaries exist, ROM walkable space remains Kanto-shaped under Asterra names.\n",
        encoding="utf-8",
    )

    print(f"Wrote {len(layouts)} layout bridge entries to {OUT}")


if __name__ == "__main__":
    main()
