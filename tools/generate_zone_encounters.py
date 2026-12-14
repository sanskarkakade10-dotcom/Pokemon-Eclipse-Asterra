#!/usr/bin/env python3
"""
Expand asterra_zone_encounters.json into per-map encounter tables and pret-ready stubs.

Usage:
  python tools/generate_zone_encounters.py
  python tools/generate_zone_encounters.py --map MAP_ROUTE1
  python tools/generate_zone_encounters.py --pret-slots 12
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ZONE_FILE = ROOT / "data/encounters/asterra_zone_encounters.json"
OUT_DIR = ROOT / "data/encounters/by_map"
HEADERS = ROOT / "data/maps/asterra_map_headers.json"

def normalize_to_slots(entries, slots=12):
    """Pick top-weighted entries and pad/trim to pret land slot count (usually 12)."""
    if not entries:
        return []
    ranked = sorted(entries, key=lambda e: -e.get("rate", 0))
    selected = ranked[:slots]
    while len(selected) < slots:
        selected.append(selected[len(selected) % max(1, len(ranked))])
    return selected[:slots]

def species_to_pret(name):
    return f"SPECIES_{name.upper()}"

def build_map_table(zone_data, map_id, zone_key, slots=12):
    zone = zone_data["zones"][zone_key]
    land = normalize_to_slots(zone.get("land", []), slots)
    water = zone.get("water", [])
    cave = zone.get("cave", [])
    return {
        "map": map_id,
        "zone": zone_key,
        "zone_label": zone.get("label"),
        "level_band": zone.get("level_band"),
        "land": [
            {
                "species": e["species"],
                "species_pret": species_to_pret(e["species"]),
                "min_level": e["min_level"],
                "max_level": e["max_level"],
                "rate": e.get("rate", 0),
                "gen": e.get("gen"),
                "note": e.get("note"),
            }
            for e in land
        ],
        "water": [
            {
                "species": e["species"],
                "species_pret": species_to_pret(e["species"]),
                "min_level": e["min_level"],
                "max_level": e["max_level"],
                "rate": e.get("rate", 0),
                "gen": e.get("gen"),
            }
            for e in water
        ],
        "cave": [
            {
                "species": e["species"],
                "species_pret": species_to_pret(e["species"]),
                "min_level": e["min_level"],
                "max_level": e["max_level"],
                "rate": e.get("rate", 0),
                "gen": e.get("gen"),
            }
            for e in cave
        ],
    }

def pret_land_snippet(table):
    lines = [
        f'// Asterra zone encounters: {table["map"]} ({table["zone"]})',
        f'// Level band: {table["level_band"]}',
        '"land_mons": {',
        '  "encounter_rate": 21,',
        '  "mons": [',
    ]
    for e in table["land"]:
        lines.append(
            f'    {{ "min_level": {e["min_level"]}, "max_level": {e["max_level"]}, '
            f'"species": "{e["species_pret"]}" }},'
        )
    lines.append("  ]")
    lines.append("}")
    return "\n".join(lines) + "\n"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--map", help="Only generate one map id")
    parser.add_argument("--pret-slots", type=int, default=12)
    args = parser.parse_args()

    zone_data = json.loads(ZONE_FILE.read_text(encoding="utf-8"))
    overrides = zone_data.get("map_zone_override", {})

    # Prefer headers if present for full map list
    maps = list(overrides.keys())
    if HEADERS.exists():
        headers = json.loads(HEADERS.read_text(encoding="utf-8"))
        maps_obj = headers.get("maps", {})
        if isinstance(maps_obj, dict):
            maps = list(maps_obj.keys())

    if args.map:
        maps = [args.map]

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    index = {"version": zone_data.get("version"), "maps": {}}

    for map_id in maps:
        zone_key = overrides.get(map_id)
        if not zone_key:
            # fallback: try map header zone field
            if HEADERS.exists():
                headers = json.loads(HEADERS.read_text(encoding="utf-8"))
                m = headers.get("maps", {}).get(map_id, {})
                zone_key = m.get("zone")
        if not zone_key or zone_key not in zone_data["zones"]:
            print(f"skip {map_id}: no zone")
            continue
        table = build_map_table(zone_data, map_id, zone_key, args.pret_slots)
        out_path = OUT_DIR / f"{map_id.lower()}.json"
        out_path.write_text(json.dumps(table, indent=2) + "\n", encoding="utf-8")
        stub_path = OUT_DIR / f"{map_id.lower()}.pret_stub.txt"
        stub_path.write_text(pret_land_snippet(table), encoding="utf-8")
        index["maps"][map_id] = {
            "zone": zone_key,
            "file": str(out_path.relative_to(ROOT)),
            "land_count": len(table["land"]),
            "gens": sorted({e.get("gen") for e in table["land"] if e.get("gen") is not None}),
        }
        print(f"wrote {out_path.name} ({zone_key})")

    index_path = ROOT / "data/encounters/encounter_index.json"
    index_path.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
    print(f"index -> {index_path} ({len(index['maps'])} maps)")

if __name__ == "__main__":
    main()
