#!/usr/bin/env python3
"""
Generate sample blockmap layouts for all Asterra maps from map headers.
Produces JSON of tile grids, dimensions, and notes to guide pret map editor or overlay injection.
"""
import json
from pathlib import Path

def generate_blockmaps(headers_path="data/maps/asterra_map_headers.json",
                       output_path="data/maps/sample_blockmaps.json"):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(headers_path) as f:
        headers = json.load(f)

    maps = {}
    for m in headers.get("maps", []):
        mid = m["id"].lower()
        mtype = m.get("type", "route")
        # Default dimensions by type
        if mtype == "town":
            w, h = 25, 20
            tileset = "town_general"
        elif mtype == "route":
            w, h = 40, 20
            tileset = "route_general"
        elif mtype == "forest":
            w, h = 35, 30
            tileset = "forest"
        elif mtype == "dungeon":
            w, h = 30, 30
            tileset = "ruins_cave"
        elif mtype == "mountain":
            w, h = 35, 25
            tileset = "mountain"
        elif mtype == "league":
            w, h = 30, 25
            tileset = "league_interior"
        elif mtype == "endgame":
            w, h = 40, 30
            tileset = "eclipse_core"
        else:
            w, h = 20, 20
            tileset = "generic"

        # Simple sample grid: border walls, path in middle, grass elsewhere
        grid = [[1 for _ in range(w)] for _ in range(h)]  # 1 = grass/floor
        # Add a simple path
        for x in range(w):
            grid[h // 2][x] = 2  # 2 = path
        for y in range(h):
            grid[y][w // 2] = 2

        maps[mid] = {
            "id": m["id"],
            "name": m.get("name"),
            "type": mtype,
            "width": w,
            "height": h,
            "tileset": tileset,
            "sample_grid": grid,
            "connections": m.get("connections", []),
            "notes": m.get("notes", "Expand this sample into full pret blockmap with proper tiles, warps, and events.")
        }

    with open(output_path, "w") as f:
        json.dump({"region": headers.get("region"), "maps": maps}, f, indent=2)
    print(f"Full sample blockmaps generated for {len(maps)} maps at {output_path}")

if __name__ == "__main__":
    generate_blockmaps()
