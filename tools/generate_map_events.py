#!/usr/bin/env python3
"""
Simple scaffold generator for map event strings and trainer parties
from Asterra JSON data. Outputs pret-style stubs for overlay injection.

Usage: python tools/generate_map_events.py data/trainers/route3_early_trainers.json
"""
import json
import sys

def generate_from_json(path):
    with open(path) as f:
        data = json.load(f)
    print(f"// Generated from {path}")
    print(f"// Map: {data.get('map', 'unknown')}")
    if 'trainers' in data:
        for t in data['trainers']:
            print(f"// Trainer {t['id']}: {t['name']} ({t['class']})")
            for mon in t['party']:
                print(f"//   {mon['species']} Lv{mon['level']}")
            print(f"//   Before: {t.get('dialogue_before', '')}")
            print()
    if 'npcs' in data:
        for n in data['npcs']:
            print(f"// NPC {n['id']}: {n['name']}")
            print(f"//   {n['dialogue']}")
            print()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: generate_map_events.py <json>")
        sys.exit(1)
    generate_from_json(sys.argv[1])
