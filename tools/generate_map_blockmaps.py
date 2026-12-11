#!/usr/bin/env python3
"""
Generate sample blockmap layouts for all Asterra maps from map headers (dict schema).
Produces JSON of tile grids, dimensions, tilesets, and connection notes for pret map work.
Compatible with data/maps/asterra_map_headers.json v1.2+ (maps as object, not list).
"""
import json
from pathlib import Path

TYPE_DEFAULTS = {
    "town": (25, 20, "town_general"),
    "city": (30, 24, "city_general"),
    "route": (40, 20, "route_general"),
    "forest": (35, 30, "forest"),
    "marsh": (36, 28, "marsh"),
    "desert": (38, 26, "desert"),
    "ruins": (28, 28, "ruins_cave"),
    "cave": (30, 30, "ice_cave"),
    "mountain": (35, 28, "mountain"),
    "island": (24, 20, "island"),
    "endgame": (40, 32, "eclipse_core"),
}

def generate_blockmaps(
    headers_path="data/maps/asterra_map_headers.json",
    output_path="data/maps/sample_blockmaps.json",
):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(headers_path, encoding="utf-8") as f:
        headers = json.load(f)

    maps_obj = headers.get("maps", {})
    if isinstance(maps_obj, list):
        # legacy list form
        items = [(m.get("id"), m) for m in maps_obj]
    else:
        items = list(maps_obj.items())

    maps_out = {}
    for mid, m in items:
        mtype = m.get("type", "route")
        w, h, tileset = TYPE_DEFAULTS.get(mtype, (20, 20, "generic"))

        # Simple sample grid: floor + cross path
        grid = [[1 for _ in range(w)] for _ in range(h)]  # 1 = floor/grass
        cy, cx = h // 2, w // 2
        for x in range(w):
            grid[cy][x] = 2  # path
        for y in range(h):
            grid[y][cx] = 2

        # Light border
        for x in range(w):
            grid[0][x] = 0
            grid[h - 1][x] = 0
        for y in range(h):
            grid[y][0] = 0
            grid[y][w - 1] = 0

        maps_out[mid] = {
            "id": mid,
            "name": m.get("name"),
            "type": mtype,
            "zone": m.get("zone"),
            "width": w,
            "height": h,
            "tileset": tileset,
            "sample_grid": grid,
            "connections": m.get("connections", []),
            "priority": m.get("priority"),
            "notes": (
                "Sample only. Expand into full pret blockmap with proper metatiles, "
                "borders, warps, and events. Geometry still provisional until custom layouts."
            ),
        }

    out = {
        "version": "2.8",
        "source": headers.get("source", "asterra_map_headers.json"),
        "starting_map": headers.get("starting_map"),
        "map_count": len(maps_out),
        "maps": maps_out,
    }
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
        f.write("\n")
    print(f"Sample blockmaps generated for {len(maps_out)} maps -> {output_path}")

if __name__ == "__main__":
    generate_blockmaps()
