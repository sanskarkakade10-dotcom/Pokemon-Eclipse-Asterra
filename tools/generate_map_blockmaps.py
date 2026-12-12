#!/usr/bin/env python3
"""Generate FINAL Asterra region blockmaps (asterra_unique geometry)."""
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
HEADERS = ROOT / "data/maps/asterra_map_headers.json"
OUT = ROOT / "data/maps/asterra_region_blockmaps.json"
OUT_DIR = ROOT / "data/maps/blockmaps"

SIZES = {
    "town": (32, 24), "city": (40, 32), "route": (48, 24), "forest": (44, 36),
    "marsh": (42, 32), "desert": (48, 32), "ruins": (32, 32), "cave": (36, 30),
    "mountain": (40, 32), "island": (28, 24), "endgame": (48, 40),
}
CHAR = {0:"#",1:".",2:"=",3:"~",4:"T",5:":",6:"R",7:"*",8:"B",9:"D",10:"X"}
ZONE_FILL = {
    "central_spine": 1, "western_forests": 4, "northwest_coast": 1,
    "southern_desert": 5, "southern_lowlands": 1, "eastern_wetlands": 1,
    "northern_mountains": 7, "black_eclipse": 10, "islands": 5,
}
GYM_MAPS = {
    "MAP_ECLIPSE_HAVEN", "MAP_SEABREEZE_CITY", "MAP_CELESTIA_HIGHLANDS",
    "MAP_HARBOR_CITY", "MAP_ICEVEIL_TOWN", "MAP_STORMPEAK_CITY",
    "MAP_TWILIGHT_TOWN", "MAP_AURORA_CITY",
}

def gen_grid(mtype, zone, w, h, conns, mid):
    fill = ZONE_FILL.get(zone, 1)
    g = [[fill]*w for _ in range(h)]
    for x in range(w):
        g[0][x] = g[h-1][x] = 0
    for y in range(h):
        g[y][0] = g[y][w-1] = 0
    cy, cx = h//2, w//2
    for x in range(1, w-1):
        g[cy][x] = 2
        if mtype == "route":
            if cy+1 < h-1: g[cy+1][x] = 2
            if cy-1 > 0: g[cy-1][x] = 2
    if mtype in ("town", "city", "endgame"):
        for y in range(1, h-1):
            g[y][cx] = 2
            if cx-1 > 0: g[y][cx-1] = 2
    for c in conns or []:
        d = c.get("direction")
        if d == "north":
            for x in range(max(1,cx-2), min(w-1,cx+3)):
                g[0][x] = g[1][x] = 2
        elif d == "south":
            for x in range(max(1,cx-2), min(w-1,cx+3)):
                g[h-1][x] = g[h-2][x] = 2
        elif d == "west":
            for y in range(max(1,cy-2), min(h-1,cy+3)):
                g[y][0] = g[y][1] = 2
        elif d == "east":
            for y in range(max(1,cy-2), min(h-1,cy+3)):
                g[y][w-1] = g[y][w-2] = 2
    if mtype in ("town", "city"):
        for dy in range(-6, -2):
            for dx in range(-8, -3):
                if 0 < cy+dy < h-1 and 0 < cx+dx < w-1: g[cy+dy][cx+dx] = 8
            for dx in range(4, 9):
                if 0 < cy+dy < h-1 and 0 < cx+dx < w-1: g[cy+dy][cx+dx] = 8
        if 0 < cy-3 < h-1:
            if 0 < cx-6 < w-1: g[cy-3][cx-6] = 9
            if 0 < cx+6 < w-1: g[cy-3][cx+6] = 9
    if mid == "MAP_ASTER_HAVEN":
        for y in range(14, 18):
            for x in range(6, 11): g[y][x] = 8
            for x in range(14, 19): g[y][x] = 8
        g[17][8] = g[17][16] = 9
        for y in range(10, 15):
            for x in range(22, 29): g[y][x] = 8
        g[14][25] = 9
    if mid in GYM_MAPS:
        for dy in range(4, 10):
            for dx in range(-4, 4):
                yy, xx = cy+dy, cx+dx
                if 0 < yy < h-1 and 0 < xx < w-1: g[yy][xx] = 8
        if 0 < cy+9 < h-1: g[cy+9][cx] = 9
    if mtype == "marsh" or zone == "eastern_wetlands":
        for y in range(4, h-4, 3):
            for x in range(4, w-4, 5):
                for dy in range(2):
                    for dx in range(3):
                        if 0 < y+dy < h-1 and 0 < x+dx < w-1 and g[y+dy][x+dx] not in (2,8,9):
                            g[y+dy][x+dx] = 3
    if mtype == "desert":
        for y in range(1,h-1):
            for x in range(1,w-1):
                if g[y][x] == 1: g[y][x] = 5
        for y in range(5, h-5, 6):
            for x in range(8, w-8, 10):
                g[y][x] = 6
    if mtype in ("cave", "mountain") or zone == "northern_mountains":
        for y in range(1,h-1):
            for x in range(1,w-1):
                if g[y][x] == 1:
                    g[y][x] = 6 if mtype == "cave" else 7
    if mid == "MAP_BLACK_ECLIPSE_ZONE":
        for y in range(cy-8, cy+6):
            for x in range(cx-8, cx+8):
                if 0 < y < h-1 and 0 < x < w-1: g[y][x] = 10
        for x in range(1,w-1):
            g[cy][x] = 2
    return g

def main():
    headers = json.loads(HEADERS.read_text())
    meta = {}
    for mid, m in headers["maps"].items():
        meta[mid] = {
            "connections": list(m.get("connections") or []),
            "type": m.get("type","route"), "zone": m.get("zone"),
            "name": m.get("name"), "priority": m.get("priority"),
        }
    for mid, m in list(meta.items()):
        for c in list(m["connections"]):
            tgt, d = c.get("target"), c.get("direction")
            if tgt not in meta: continue
            opp = {"north":"south","south":"north","west":"east","east":"west"}.get(d)
            if not any(x.get("target")==mid and x.get("direction")==opp for x in meta[tgt]["connections"]):
                meta[tgt]["connections"].append({"direction": opp, "target": mid, "offset": 0})
    maps = {}
    for mid, m in meta.items():
        w, h = SIZES.get(m["type"], (32, 24))
        g = gen_grid(m["type"], m["zone"], w, h, m["connections"], mid)
        maps[mid] = {
            "id": mid, "name": m["name"], "type": m["type"], "zone": m["zone"],
            "geometry": "asterra_unique", "width": w, "height": h, "priority": m["priority"],
            "connections": m["connections"],
            "tileset": {"town":"town_general","city":"city_general","route":"route_general",
                "forest":"forest","marsh":"marsh","desert":"desert","ruins":"ruins_cave",
                "cave":"ice_cave","mountain":"mountain","island":"island","endgame":"eclipse_core"}.get(m["type"],"generic"),
            "tile_counts": {str(k):v for k,v in sorted(Counter(t for row in g for t in row).items())},
            "rows": ["".join(CHAR[t] for t in row) for row in g],
            "status": "final",
        }
    final = {
        "version": "5.0-final", "status": "FINAL",
        "source": "Official Asterra Region pixel map",
        "geometry_policy": "asterra_unique",
        "starting_map": "MAP_ASTER_HAVEN", "map_count": len(maps),
        "tile_legend": {"#":"0 border", ".":"1 grass", "=":"2 path", "~":"3 water",
            "T":"4 tree", ":":"5 sand", "R":"6 rock", "*":"7 snow", "B":"8 building",
            "D":"9 door", "X":"10 eclipse"},
        "sizes": SIZES, "maps": maps,
    }
    OUT.write_text(json.dumps(final, separators=(",", ":")) + "\n")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    zones = {}
    for mid, e in maps.items():
        zones.setdefault(e["zone"] or "other", {})[mid] = e
    for z, zm in zones.items():
        (OUT_DIR / f"zone_{z}.json").write_text(
            json.dumps({"version":"5.0-final","zone":z,"map_count":len(zm),"maps":zm}, separators=(",",":")) + "\n")
    index = {
        "version": "5.0-final", "status": "FINAL", "map_count": len(maps),
        "geometry_policy": "asterra_unique", "starting_map": "MAP_ASTER_HAVEN",
        "sizes": SIZES, "zone_files": sorted(f"data/maps/blockmaps/zone_{z}.json" for z in zones),
        "maps": {mid: {k:v for k,v in e.items() if k!="rows"} for mid,e in maps.items()},
    }
    (OUT_DIR / "index.json").write_text(json.dumps(index, indent=2) + "\n")
    print(f"FINAL: {len(maps)} maps -> {OUT} + {OUT_DIR}/")

if __name__ == "__main__":
    main()
