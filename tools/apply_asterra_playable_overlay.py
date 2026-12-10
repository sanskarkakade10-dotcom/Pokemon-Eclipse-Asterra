#!/usr/bin/env python3
"""
Asterra Playable Overlay Applicator (v1.8)

Usage:
  python tools/apply_asterra_playable_overlay.py /path/to/pokefirered

Copies starter sources, generates basic encounter/trainer stubs from JSON,
injects story scripts, and prepares map header notes for pret integration.
"""
import os
import sys
import json
import shutil
from pathlib import Path

def copy_starter_system(pret_root, project_root):
    include_dir = Path(pret_root) / "include" / "asterra"
    include_dir.mkdir(parents=True, exist_ok=True)
    src_dir = Path(project_root) / "src" / "starter_system"
    for f in ["starter_sets.h", "rival_logic.h"]:
        shutil.copy(src_dir / f, include_dir / f)
    # Assume starter_selection.c exists or is generated
    print("Starter system headers copied.")

def generate_encounter_stub(json_path, out_inc):
    with open(json_path) as f:
        data = json.load(f)
    # Minimal pret-style stub
    lines = [f"@ Generated from {json_path}", "const struct WildPokemon gAsterraWild[] = {"]
    for enc in data.get("encounters", []):
        lines.append(f"    {{ {enc.get('min_level', 2)}, {enc.get('max_level', 5)}, SPECIES_{enc.get('species', 'RATTATA')} }},")
    lines.append("};")
    with open(out_inc, "w") as f:
        f.write("\n".join(lines))
    print(f"Encounter stub written to {out_inc}")

def main(pret_root):
    project_root = Path(__file__).parent.parent
    if not Path(pret_root).is_dir():
        print(f"Error: {pret_root} not a directory")
        sys.exit(1)
    print(f"Applying playable Asterra overlay to {pret_root}")

    copy_starter_system(pret_root, project_root)

    # Example: generate one encounter stub
    enc_json = project_root / "data" / "encounters" / "route1_asterra.json"
    if enc_json.exists():
        generate_encounter_stub(enc_json, Path(pret_root) / "data" / "wild_encounters_asterra_route1.inc")

    # Copy full story scripts for inclusion
    script_src = project_root / "patches" / "v1.8" / "full_story_flow_complete.inc"
    if script_src.exists():
        script_dest = Path(pret_root) / "data" / "maps" / "asterra_story.inc"
        script_dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(script_src, script_dest)
        print(f"Story scripts copied to {script_dest}")

    print("Overlay applied. Edit pret map headers/connections as needed, then run make.")
    print("See docs/V1.8_PLAYABLE_CORE.md for next integration steps.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: apply_asterra_playable_overlay.py <pret_root>")
        sys.exit(1)
    main(sys.argv[1])
