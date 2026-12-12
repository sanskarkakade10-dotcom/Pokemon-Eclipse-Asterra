#!/usr/bin/env python3
"""
Draft blockmap generator for the full Asterra region.
Uses unique (non-Kanto) sizes matching the larger pixel-map geography.
Produces pattern grids + metadata for pret map work.

Usage:
  python3 tools/generate_map_blockmaps.py
  python3 tools/generate_map_blockmaps.py --full
"""
import argparse
import json
from pathlib import Path

TYPE_SIZES = {
    "town": (32, 24),
    "city": (40, 32),
    "route": (48, 24),
    "forest": (44, 36),
    "marsh": (42, 32),
    "desert": (48, 32),
    "ruins": (32, 32),
    "cave": (36, 30),
    "mountain": (40, 32),
    "island": (28, 24),
    "endgame": (48, 40),
}

TILESET = {
    "town": "town_general",
    "city": "city_general",
    "route": "route_general",
    "forest": "forest",
    "marsh": "marsh",
    "desert": "desert",
    "ruins": "ruins_cave",
    "cave": "ice_cave",
    "mountain": "mountain",
    "island": "island",
    "endgame": "eclipse_core",
}

KEEP_GRID_DEFAULT = {
    "MAP_ASTER_HAVEN", "MAP_ROUTE1", "MAP_ECLIPSE_HAVEN", "MAP_ROUTE2",
    "MAP_ROUTE12", "MAP_CELESTIA_HIGHLANDS", "MAP_SEABREEZE_CITY",
    "MAP_HARBOR_CITY", "MAP_VERDANT_FOREST", "MAP_BLACK_ECLIPSE_ZONE",
}


def fill(w, h, v=1):
    return [[v for _ in range(w)] for _ in range(h)]


def rect(grid, x0, y0, x1, y1, v):
    h, w = len(grid), len(grid[0])
    for y in range(max(0, y0), min(h, y1)):
        for x in range(max(0, x0), min(w, x1)):
            grid[y][x] = v


def hline(grid, y, x0, x1, v=2):
    w = len(grid[0])
    for x in range(max(0, x0), min(w, x1)):
        if 0 <= y < len(grid):
            grid[y][x] = v


def vline(grid, x, y0, y1, v=2):
    h = len(grid)
    for y in range(max(0, y0), min(h, y1)):
        if 0 <= x < len(grid[0]):
            grid[y][x] = v


def border(grid, v=0):
    h, w = len(grid), len(grid[0])
    for x in range(w):
        grid[0][x] = v
        grid[h - 1][x] = v
    for y in range(h):
        grid[y][0] = v
        grid[y][w - 1] = v


def mark_connection(grid, direction, v=2):
    h, w = len(grid), len(grid[0])
    cy, cx = h // 2, w // 2
    if direction == "north":
        vline(grid, cx, 0, 4, v)
        grid[1][cx] = 9
    elif direction == "south":
        vline(grid, cx, h - 4, h, v)
        grid[h - 2][cx] = 9
    elif direction == "west":
        hline(grid, cy, 0, 4, v)
        grid[cy][1] = 9
    elif direction == "east":
        hline(grid, cy, w - 4, w, v)
        grid[cy][w - 2] = 9


def layout_for(mtype, name, connections):
    w, h = TYPE_SIZES.get(mtype, (32, 24))
    grid = fill(w, h, 1)
    cy, cx = h // 2, w // 2

    if mtype in ("town", "city"):
        rect(grid, cx - 6, cy - 4, cx + 6, cy + 4, 2)
        hline(grid, cy, 2, w - 2, 2)
        vline(grid, cx, 2, h - 2, 2)
        for bx, by in [(cx - 10, cy - 8), (cx + 4, cy - 8), (cx - 10, cy + 3), (cx + 4, cy + 3)]:
            rect(grid, bx, by, bx + 5, by + 4, 8)
            if 0 <= by + 3 < h and 0 <= bx + 2 < w:
                grid[by + 3][bx + 2] = 9
        if "Eclipse" in name or "Harbor" in name or "Seabreeze" in name:
            rect(grid, 2, cy - 2, 6, cy + 3, 3)
        if "Celestia" in name:
            rect(grid, cx - 5, cy - 6, cx + 5, cy - 1, 6)
            rect(grid, cx - 3, cy - 5, cx + 3, cy - 2, 8)
    elif mtype == "route":
        hline(grid, cy, 1, w - 1, 2)
        vline(grid, w // 3, cy - 4, cy + 5, 2)
        vline(grid, 2 * w // 3, cy - 3, cy + 4, 2)
        if "1" in name:
            for t in range(4, w - 4, 7):
                grid[cy - 3][t] = 4
                grid[cy + 3][t] = 4
    elif mtype == "forest":
        for y in range(2, h - 2):
            for x in range(2, w - 2):
                if (x + y) % 3 == 0:
                    grid[y][x] = 4
        hline(grid, cy, 2, w - 2, 2)
        vline(grid, cx, 2, h - 2, 2)
        rect(grid, cx - 4, cy - 3, cx + 4, cy + 3, 1)
    elif mtype == "marsh":
        for y in range(2, h - 2):
            for x in range(2, w - 2):
                grid[y][x] = 3 if (x * 3 + y * 5) % 7 < 3 else 1
        hline(grid, cy, 2, w - 2, 2)
        for x in range(4, w - 4, 8):
            vline(grid, x, cy - 2, cy + 3, 2)
    elif mtype == "desert":
        for y in range(h):
            for x in range(w):
                grid[y][x] = 5
        hline(grid, cy, 1, w - 1, 2)
        for rx, ry in [(8, 6), (20, 10), (30, 7), (15, 16), (35, 18)]:
            if ry < h and rx < w:
                grid[ry][rx] = 6
                if ry + 1 < h:
                    grid[ry + 1][rx] = 6
    elif mtype == "ruins":
        for y in range(h):
            for x in range(w):
                grid[y][x] = 5
        rect(grid, cx - 8, cy - 8, cx + 8, cy + 8, 6)
        rect(grid, cx - 5, cy - 5, cx + 5, cy + 5, 1)
        rect(grid, cx - 2, cy - 2, cx + 2, cy + 2, 8)
        grid[cy + 2][cx] = 9
    elif mtype == "cave":
        for y in range(h):
            for x in range(w):
                grid[y][x] = 0
        rect(grid, 3, 3, w - 3, h - 3, 7)
        hline(grid, cy, 3, w - 3, 2)
        vline(grid, cx, 3, h - 3, 2)
    elif mtype == "mountain":
        for y in range(h):
            for x in range(w):
                grid[y][x] = 6 if y < 4 or y > h - 5 else 1
        hline(grid, cy, 2, w - 2, 2)
        for y in range(2, 8):
            for x in range(2, w - 2):
                if (x + y) % 4 == 0:
                    grid[y][x] = 7
    elif mtype == "island":
        for y in range(h):
            for x in range(w):
                grid[y][x] = 3 if (y < 3 or y > h - 4 or x < 3 or x > w - 4) else 1
        rect(grid, cx - 4, cy - 3, cx + 4, cy + 3, 2)
        rect(grid, cx - 2, cy - 2, cx + 2, cy + 1, 8)
        grid[cy + 1][cx] = 9
    elif mtype == "endgame":
        for y in range(h):
            for x in range(w):
                grid[y][x] = 0
        rect(grid, 4, 4, w - 4, h - 4, 1)
        rect(grid, cx - 8, cy - 8, cx + 8, cy + 8, 10)
        rect(grid, cx - 4, cy - 4, cx + 4, cy + 4, 8)
        grid[cy + 4][cx] = 9
        hline(grid, cy, 4, w - 4, 2)
        vline(grid, cx, 4, h - 4, 2)
    else:
        hline(grid, cy, 1, w - 1, 2)
        vline(grid, cx, 1, h - 1, 2)

    border(grid, 0)
    for c in connections or []:
        mark_connection(grid, c.get("direction", ""), 2)
    return w, h, grid


def summarize(grid):
    counts = {}
    for row in grid:
        for v in row:
            counts[v] = counts.get(v, 0) + 1
    return counts


def ascii_preview(grid, max_w=48, max_h=16):
    symbols = {0: "#", 1: ".", 2: "=", 3: "~", 4: "T", 5: ",", 6: "R", 7: "*", 8: "B", 9: "D", 10: "X"}
    h, w = len(grid), len(grid[0])
    step_y = max(1, h // max_h)
    step_x = max(1, w // max_w)
    lines = []
    for y in range(0, h, step_y):
        lines.append("".join(symbols.get(grid[y][x], "?") for x in range(0, w, step_x)))
    return lines


def generate(headers_path, include_all_grids=False):
    with open(headers_path, encoding="utf-8") as f:
        headers = json.load(f)
    maps_obj = headers.get("maps", {})
    items = list(maps_obj.items()) if isinstance(maps_obj, dict) else [(m["id"], m) for m in maps_obj]
    maps_out = {}
    for mid, m in items:
        mtype = m.get("type", "route")
        name = m.get("name", mid)
        conns = m.get("connections", [])
        w, h, grid = layout_for(mtype, name, conns)
        entry = {
            "id": mid,
            "name": name,
            "type": mtype,
            "zone": m.get("zone"),
            "geometry": "asterra_unique",
            "width": w,
            "height": h,
            "tileset": TILESET.get(mtype, "generic"),
            "tile_counts": summarize(grid),
            "ascii_preview": ascii_preview(grid),
            "connections": conns,
            "priority": m.get("priority"),
            "notes": (
                "DRAFT Asterra-unique blockmap (not Kanto-sized). "
                "Expand into pret metatile layout, borders, warps, and events."
            ),
        }
        if include_all_grids or mid in KEEP_GRID_DEFAULT:
            entry["sample_grid"] = grid
        else:
            entry["sample_grid_note"] = "Omitted for size; regenerate with --full"
        maps_out[mid] = entry
    return {
        "version": "4.1-draft",
        "source": "Official Asterra Region pixel map + MAP_REDESIGN.md",
        "starting_map": headers.get("starting_map"),
        "map_count": len(maps_out),
        "geometry_policy": "asterra_unique — region is larger than FireRed Kanto; do not force Kanto dimensions",
        "tile_legend": {
            "0": "wall/border", "1": "grass/floor", "2": "path", "3": "water",
            "4": "tree/dense", "5": "sand", "6": "rock", "7": "snow/ice",
            "8": "building", "9": "warp/door", "10": "eclipse_special",
        },
        "maps": maps_out,
    }


def main():
    ap = argparse.ArgumentParser(description="Generate Asterra draft blockmaps")
    ap.add_argument("--headers", default="data/maps/asterra_map_headers.json")
    ap.add_argument("--output", default="data/maps/asterra_region_blockmaps_draft.json")
    ap.add_argument("--full", action="store_true", help="Include sample_grid for every map")
    args = ap.parse_args()
    out = generate(args.headers, include_all_grids=args.full)
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    Path(args.output).write_text(json.dumps(out, indent=2) + "\n")
    print(f"Wrote {args.output} ({len(out['maps'])} maps, full_grids={args.full})")


if __name__ == "__main__":
    main()
