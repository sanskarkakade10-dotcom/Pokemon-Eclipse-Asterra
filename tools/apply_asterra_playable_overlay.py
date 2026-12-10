#!/usr/bin/env python3
"""
Asterra Playable Overlay Applicator (v1.9)

Enhanced version: copies starters, runs full data generator for all encounters/trainers,
injects complete story scripts, and prepares map notes.

Usage:
  python tools/apply_asterra_playable_overlay.py /path/to/pokefirered
"""
import os
import sys
import json
import shutil
import subprocess
from pathlib import Path

def copy_starter_system(pret_root, project_root):
    include_dir = Path(pret_root) / "include" / "asterra"
    include_dir.mkdir(parents=True, exist_ok=True)
    src_dir = Path(project_root) / "src" / "starter_system"
    for f in ["starter_sets.h", "rival_logic.h"]:
        if (src_dir / f).exists():
            shutil.copy(src_dir / f, include_dir / f)
    # Copy selection C if present
    sel_c = src_dir / "starter_selection.c"
    if sel_c.exists():
        shutil.copy(sel_c, Path(pret_root) / "src" / "asterra_starter_selection.c")
    print("Starter system headers and sources copied.")

def run_data_generator(project_root, pret_root):
    gen_script = project_root / "tools" / "generate_pret_data.py"
    out_dir = Path(pret_root) / "data" / "asterra_generated"
    out_dir.mkdir(parents=True, exist_ok=True)
    result = subprocess.run([sys.executable, str(gen_script), str(out_dir)], cwd=project_root, capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print(result.stderr)
        print("Warning: data generator had issues, continuing.")
    else:
        print(f"Full encounter and trainer stubs generated in {out_dir}")

def main(pret_root):
    project_root = Path(__file__).parent.parent
    if not Path(pret_root).is_dir():
        print(f"Error: {pret_root} not a directory")
        sys.exit(1)
    print(f"Applying enhanced playable Asterra overlay to {pret_root}")

    copy_starter_system(pret_root, project_root)
    run_data_generator(project_root, pret_root)

    # Copy full story scripts for inclusion
    script_src = project_root / "patches" / "v1.8" / "full_story_flow_complete.inc"
    if script_src.exists():
        script_dest = Path(pret_root) / "data" / "maps" / "asterra_story.inc"
        script_dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(script_src, script_dest)
        print(f"Story scripts copied to {script_dest}")

    # Copy map headers for reference
    map_json = project_root / "data" / "maps" / "asterra_map_headers_expanded.json"
    if map_json.exists():
        shutil.copy(map_json, Path(pret_root) / "data" / "maps" / "asterra_map_headers.json")
        print("Map headers reference copied.")

    print("Enhanced overlay applied. Include generated .inc files and wire map connections, then run make.")
    print("See docs/V1.9_AUTOMATED_CONVERTERS.md for next steps.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: apply_asterra_playable_overlay.py <pret_root>")
        sys.exit(1)
    main(sys.argv[1])
