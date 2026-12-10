#!/usr/bin/env python3
"""
Asterra Pret Data Generator (v1.9)

Scans data/encounters/*.json and data/trainers/*.json to generate pret-compatible .inc stubs
for wild encounters and trainer parties.

Usage:
  python tools/generate_pret_data.py [output_dir]

Outputs to build/ or specified dir for inclusion in pret source.
"""
import os
import sys
import json
from pathlib import Path

def generate_encounters(project_root, out_dir):
    enc_dir = project_root / "data" / "encounters"
    out_dir.mkdir(parents=True, exist_ok=True)
    for json_file in enc_dir.glob("*.json"):
        with open(json_file) as f:
            data = json.load(f)
        map_name = data.get("map", json_file.stem).replace(" ", "_")
        lines = [
            f"// Generated Asterra wild encounters for {map_name} from {json_file.name}",
            "const struct WildPokemon gAsterraWild_{}[] = {{".format(map_name),
        ]
        for enc in data.get("encounters", []):
            species = enc.get("species", "RATTATA").upper().replace(" ", "_")
            lines.append(f"    {{ {enc.get('min_level', 2)}, {enc.get('max_level', 5)}, SPECIES_{species} }},  // slot {enc.get('slot', '?')}")
        lines.append("};")
        lines.append("")
        out_path = out_dir / f"wild_{map_name.lower()}.inc"
        out_path.write_text("\n".join(lines))
        print(f"Generated {out_path}")

def generate_trainers(project_root, out_dir):
    tr_dir = project_root / "data" / "trainers"
    for json_file in tr_dir.glob("*.json"):
        with open(json_file) as f:
            data = json.load(f)
        # Assume structure with parties or trainers list; adapt as needed
        name = json_file.stem
        lines = [f"// Generated Asterra trainer stubs for {name}", "// Include in appropriate trainer data files"]
        # Minimal: list parties if present
        parties = data.get("parties", data.get("trainers", []))
        if isinstance(parties, list):
            for i, party in enumerate(parties):
                pname = party.get("name", f"Trainer{i}").replace(" ", "_")
                lines.append(f"// Party for {pname}: {party.get('pokemon', [])}")
        out_path = out_dir / f"trainers_{name}.inc"
        out_path.write_text("\n".join(lines))
        print(f"Generated {out_path}")

def main():
    project_root = Path(__file__).parent.parent
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else project_root / "build" / "asterra_generated"
    print(f"Generating pret data stubs to {out_dir}")
    generate_encounters(project_root, out_dir)
    generate_trainers(project_root, out_dir)
    print("Data generation complete. Wire .inc files into pret map/trainer sources.")

if __name__ == "__main__":
    main()
