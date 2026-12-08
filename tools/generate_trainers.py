#!/usr/bin/env python3
"""
Convert Asterra JSON trainer tables into pret-style trainer party stubs.

Usage: python tools/generate_trainers.py data/trainers/route1_early_trainers.json
"""

import json
import sys
from pathlib import Path

def generate_stub(json_path: Path):
    data = json.loads(json_path.read_text(encoding='utf-8'))
    map_name = data.get('map', 'UnknownMap')
    trainers = data.get('trainers', [])
    
    lines = [
        f'// Asterra generated trainer stub for {map_name} (from {json_path.name})',
        f'// Version: {data.get("version", "scaffold")}',
        f'// Notes: {data.get("notes", "")}',
        '//',
        '// To be injected into data/trainers or map events',
        '//',
    ]
    
    for t in trainers:
        lines.append(f'// Trainer: {t["id"]} ({t["class"]} {t["name"]})')
        lines.append(f'// Reward: {t.get("reward", 0)}')
        lines.append(f'// Before: {t.get("dialogue_before", "")}')
        lines.append('// Party:')
        for mon in t.get('party', []):
            lines.append(f'//   - {mon["species"]} Lv{mon["level"]}')
        lines.append(f'// After: {t.get("dialogue_after", "")}')
        lines.append('')
    
    return '\n'.join(lines) + '\n'

def main():
    if len(sys.argv) < 2:
        print('Usage: generate_trainers.py <json_file>')
        sys.exit(1)
    json_path = Path(sys.argv[1])
    if not json_path.exists():
        print(f'File not found: {json_path}')
        sys.exit(1)
    stub = generate_stub(json_path)
    out_path = json_path.with_suffix('.trainer_stub.txt')
    out_path.write_text(stub, encoding='utf-8')
    print(f'Wrote stub to {out_path}')
    print(stub)

if __name__ == '__main__':
    main()
