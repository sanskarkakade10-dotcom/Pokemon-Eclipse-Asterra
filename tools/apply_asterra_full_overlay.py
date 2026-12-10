#!/usr/bin/env python3
"""
Asterra Full Overlay Application (v1.7 improved)

Usage (after cloning pret/pokefirered):
  python tools/apply_asterra_full_overlay.py /path/to/pokefirered

This script outlines concrete steps to inject Asterra data, scripts, and map headers
into a pret source tree. Extend with actual file copies, JSON-to-inc converters, and sed/replacements.
"""
import os
import sys
import json
import shutil

def main(pret_root):
    if not os.path.isdir(pret_root):
        print(f"Error: {pret_root} is not a directory")
        sys.exit(1)
    print(f"Applying Asterra overlay to {pret_root}")

    # Step 1: Copy starter system headers and sources
    asterra_include = os.path.join(pret_root, "include", "asterra")
    os.makedirs(asterra_include, exist_ok=True)
    # TODO: shutil.copy from project src/starter_system/* to pret_root

    # Step 2: Convert and inject encounter tables from data/encounters/*.json
    # TODO: call generate_wild_encounters.py and copy resulting .inc to pret data/wild_encounters

    # Step 3: Convert and inject trainer data from data/trainers/*.json
    # TODO: generate pret trainer .inc files and copy to pret data/trainers

    # Step 4: Inject map scripts from patches/*/*.inc into pret map scripts
    # TODO: append or replace relevant sections in pret src/data/maps/ or event scripts

    # Step 5: Update map headers from data/maps/asterra_map_headers_expanded.json
    # TODO: parse JSON and update pret map_headers or connection data

    # Step 6: Rename towns/routes and inject identity strings
    # TODO: sed replacements for Kanto names -> Asterra names in pret strings

    print("Overlay outline complete. Run make in pret root to build GBA ROM.")
    print("See docs/V1.7_RC_POLISH.md for full integration checklist.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: apply_asterra_full_overlay.py <pret_root>")
        sys.exit(1)
    main(sys.argv[1])
