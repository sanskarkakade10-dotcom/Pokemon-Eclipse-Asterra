#!/usr/bin/env python3
"""
Convert Asterra JSON encounter tables into pret/pokefirered-style wild_encounters comments
or stub data for overlay injection.

Usage: python tools/generate_wild_encounters.py data/encounters/route1_asterra.json
"""

import json
import sys
from pathlib import Path

def generate_stub(json_path: Path):
    data = json.loads(json_path.read_text(encoding='utf-8'))
    map_name = data.get('map', 'UnknownMap')
    encounters = data.get('encounters', [])
    
    lines = [
        f'// Asterra generated stub for {map_name} (from {json_path.name})',
        f'// Version: {data.get("version", "scaffold")}',
        f'// Notes: {data.get("notes", "")}',
        '//',
        f'// Land encounters for {map_name}:',
        '// (to be injected into data/wild_encounters.json or the corresponding .inc)',
        '//',
    ]
    
    total_rate = sum(e.get('rate', 0) for e in encounters)
    lines.append(f'// Total rate sum: {total_rate} (should be 100 for standard tables)')
    lines.append('')
    
    for e in encounters:
        species = e['species']
        min_lvl = e['min_level']
        max_lvl = e['max_level']
        rate = e.get('rate', 0)
        slot = e.get('slot', '?')
        lines.append(f'// Slot {slot}: {species} (Lv {min_lvl}-{max_lvl}) rate {rate}%')
    
    lines.append('')
    lines.append('// Example pret land_encounters entry format:')
    lines.append('// {')
    lines.append(f'//   "map": "MAP_{map_name.upper()}",')
    lines.append('//   "base_label": "gWildMonHeaders",')
    lines.append('//   "land_mons": {')
    lines.append('//     "encounter_rate": 20,')
    lines.append('//     "mons": [')
    for e in encounters[:5]:  # sample first few
        lines.append(f'//       {{ "species": "SPECIES_{e["species"].upper()}", "min_level": {e["min_level"]}, "max_level": {e["max_level"]} }},')
    lines.append('//       // ... remaining slots')
    lines.append('//     ]')
    lines.append('//   }')
    lines.append('// }')
    
    return '\n'.join(lines) + '\n'

def main():
    if len(sys.argv) < 2:
        print('Usage: generate_wild_encounters.py <json_file>')
        sys.exit(1)
    json_path = Path(sys.argv[1])
    if not json_path.exists():
        print(f'File not found: {json_path}')
        sys.exit(1)
    stub = generate_stub(json_path)
    out_path = json_path.with_suffix('.wild_stub.txt')
    out_path.write_text(stub, encoding='utf-8')
    print(f'Wrote stub to {out_path}')
    print(stub)

if __name__ == '__main__':
    main()
