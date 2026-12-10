#!/usr/bin/env python3
"""
Stub for packaging the final Asterra ROM after pret build and overlay.
Copies .gba, generates metadata, and notes for release.
"""
import shutil
from pathlib import Path
from datetime import datetime

def package_rom(source_gba="build/pokefirered/pokefirered.gba", output_dir="releases"):
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    if not Path(source_gba).exists():
        print("Source GBA not found. Run pret build first after overlay.")
        return
    timestamp = datetime.now().strftime("%Y%m%d")
    dest = Path(output_dir) / f"Pokemon_Eclipse_Asterra_v2.1_{timestamp}.gba"
    shutil.copy(source_gba, dest)
    meta = {
        "version": "2.1-rc",
        "title": "Pokémon Eclipse — Asterra",
        "based_on": "FireRed pret",
        "notes": "Full scaffolding applied. Playtest from Aster Haven to post-game."
    }
    with open(Path(output_dir) / "release_meta.json", "w") as f:
        json.dump(meta, f, indent=2)
    print(f"Packaged ROM to {dest}")

if __name__ == "__main__":
    import json
    package_rom()
