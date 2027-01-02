#!/usr/bin/env python3
"""Emit pret-compatible map.json stubs for the Asterra early path."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "data/maps/early_path_map_stubs_bundle.json"
OUT = ROOT / "data/maps/pret_stubs"

def main():
    if not BUNDLE.exists():
        raise SystemExit(f"Missing {BUNDLE}")
    bundle = json.loads(BUNDLE.read_text())
    OUT.mkdir(parents=True, exist_ok=True)
    for folder, data in bundle["maps"].items():
        d = OUT / folder
        d.mkdir(parents=True, exist_ok=True)
        (d / "map.json").write_text(json.dumps(data, indent=2) + "\n")
        print(f"  {folder}/map.json")
    print(f"Wrote {len(bundle['maps'])} pret map stubs under data/maps/pret_stubs/")

if __name__ == "__main__":
    main()
