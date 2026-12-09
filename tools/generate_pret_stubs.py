#!/usr/bin/env python3
"""
Generate pret/pokefirered-compatible stubs from Asterra JSON data.

Supports:
- Wild encounters (data/encounters/*.json)
- Trainer parties (data/trainers/*.json)

Usage:
  python tools/generate_pret_stubs.py data/encounters/route1_asterra.json
  python tools/generate_pret_stubs.py data/trainers/aster_haven_gym.json
"""

import json
import sys
from pathlib import Path

def generate_encounter_stub(data: dict, source: str) -> str:
    map_name = data.get("map", "UnknownMap")
    encounters = data.get("encounters", [])
    lines = [
        f"// Asterra pret stub for {map_name} (from {source})",
        f"// Version: {data.get('version', 'scaffold')}",
        f"// Notes: {data.get('notes', '')}",
        "//",
        "// Suggested injection into data/wild_encounters.json or corresponding .inc",
        "//",
        "// Land encounters:",
    ]
    for e in encounters:
        species = e.get("species", "Unknown").upper()
        min_lvl = e.get("min_level", 1)
        max_lvl = e.get("max_level", 1)
        rate = e.get("rate", 0)
        slot = e.get("slot", "?")
        lines.append(f"// Slot {slot}: SPECIES_{species} Lv{min_lvl}-{max_lvl} ({rate}%)")
    lines.append("")
    lines.append("// Example land_mons structure (adapt for pret):")
    lines.append("// \"mons\": [")
    for e in encounters[:3]:
        lines.append(f"//   {{ \"species\": \"SPECIES_{e['species'].upper()}\", \"min_level\": {e['min_level']}, \"max_level\": {e['max_level']} }},")
    lines.append("//   // ... remaining")
    lines.append("// ]")
    return "\n".join(lines) + "\n"

def generate_trainer_stub(data: dict, source: str) -> str:
    name = data.get("name", data.get("trainer", "UnknownTrainer"))
    party = data.get("party", data.get("pokemon", []))
    lines = [
        f"// Asterra pret stub for trainer {name} (from {source})",
        f"// Notes: {data.get('notes', '')}",
        "//",
        "// Suggested trainer party for pret data/trainers or .inc",
        "//",
    ]
    for i, mon in enumerate(party):
        species = mon.get("species", "Unknown").upper()
        level = mon.get("level", 5)
        moves = mon.get("moves", [])
        item = mon.get("item", "NONE")
        lines.append(f"// {i+1}: SPECIES_{species} Lv{level} @ {item}")
        if moves:
            lines.append(f"//    Moves: {', '.join(moves)}")
    return "\n".join(lines) + "\n"

def main():
    if len(sys.argv) < 2:
        print("Usage: generate_pret_stubs.py <json_file>")
        sys.exit(1)
    json_path = Path(sys.argv[1])
    if not json_path.exists():
        print(f"File not found: {json_path}")
        sys.exit(1)
    data = json.loads(json_path.read_text(encoding="utf-8"))
    if "encounters" in data:
        stub = generate_encounter_stub(data, json_path.name)
    elif "party" in data or "pokemon" in data:
        stub = generate_trainer_stub(data, json_path.name)
    else:
        print("Unrecognized JSON format (expected encounters or party)")
        sys.exit(1)
    out_path = json_path.with_suffix(".pret_stub.txt")
    out_path.write_text(stub, encoding="utf-8")
    print(f"Wrote pret stub to {out_path}")
    print(stub)

if __name__ == "__main__":
    main()
