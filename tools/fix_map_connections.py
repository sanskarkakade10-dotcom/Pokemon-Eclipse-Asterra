#!/usr/bin/env python3
"""
Apply bidirectional connection fixes to asterra_map_headers.json.
Run after editing headers, then validate_map_connections.py.
"""
import json
from pathlib import Path

HEADERS = Path("data/maps/asterra_map_headers.json")

FIXES = [
    # (map_id, connection_dict) — only added if not already present
    ("MAP_ROUTE1", {"direction": "west", "target": "MAP_VERDANT_FOREST", "offset": 0}),
    ("MAP_ROUTE1", {"direction": "south", "target": "MAP_DESERT_RUINS", "offset": 0}),
    ("MAP_GLACIER_PASS", {"direction": "south", "target": "MAP_ROUTE13", "offset": 0}),
    ("MAP_GLACIER_PASS", {"direction": "north", "target": "MAP_FROSTPEAK_MOUNTAINS", "offset": 0}),
    ("MAP_ROUTE15", {"direction": "east", "target": "MAP_ROUTE18", "offset": 0}),
    ("MAP_ROUTE16", {"direction": "west", "target": "MAP_ROUTE18", "offset": 0}),
    ("MAP_ROUTE13", {"direction": "north", "target": "MAP_ICEVEIL_TOWN", "offset": 0}),
]

# Direction correction for Desert Ruins (pixel map: north of ruins is toward Route 1 area)
REPLACE = [
    ("MAP_DESERT_RUINS", "MAP_ROUTE1", {"direction": "north", "target": "MAP_ROUTE1", "offset": 0}),
]

def has_conn(maps, mid, direction, target):
    for c in maps[mid].get("connections", []):
        if c.get("direction") == direction and c.get("target") == target:
            return True
    return False

def main():
    data = json.loads(HEADERS.read_text(encoding="utf-8"))
    maps = data["maps"]
    added = 0
    for mid, conn in FIXES:
        if mid not in maps:
            print("skip missing", mid)
            continue
        if not has_conn(maps, mid, conn["direction"], conn["target"]):
            maps[mid].setdefault("connections", []).append(conn)
            added += 1
            print(f"+ {mid} --{conn['direction']}--> {conn['target']}")
    for mid, target, new_conn in REPLACE:
        if mid not in maps:
            continue
        maps[mid]["connections"] = [
            c for c in maps[mid].get("connections", []) if c.get("target") != target
        ]
        maps[mid]["connections"].append(new_conn)
        print(f"~ {mid} -> {target} set to {new_conn['direction']}")
    HEADERS.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Done. Added {added} links. Run tools/validate_map_connections.py next.")

if __name__ == "__main__":
    main()
