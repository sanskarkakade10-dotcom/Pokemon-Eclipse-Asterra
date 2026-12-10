#!/usr/bin/env python3
"""
Asterra Full Overlay Application Stub (v1.6)

Usage (after cloning pret/pokefirered):
  python tools/apply_asterra_full_overlay.py /path/to/pokefirered

This script outlines the steps to inject Asterra data, scripts, and map headers
into a pret source tree. Extend with actual file copies and sed/replacements
as the CI workflow matures.
"""
import os
import sys
import json

def main(pret_root):
    if not os.path.isdir(pret_root):
        print(f"Error: {pret_root} is not a directory")
        sys.exit(1)
    print(f"Applying Asterra overlay to {pret_root}")
    # TODO: copy data/encounters/*.json → pret wild encounter tables
    # TODO: copy data/trainers/*.json → pret trainer data
    # TODO: inject patches/*/ *.inc into map scripts
    # TODO: update map headers from data/maps/asterra_map_headers_expanded.json
    # TODO: rename town/route strings
    print("Overlay stub complete. Run make to build GBA ROM.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: apply_asterra_full_overlay.py <pret_root>")
        sys.exit(1)
    main(sys.argv[1])
