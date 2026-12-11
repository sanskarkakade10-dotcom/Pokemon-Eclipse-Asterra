#!/usr/bin/env python3
"""
Pokémon sprite pipeline for Asterra.

Sources (as specified):
1. https://msikma.github.io/pokesprite/overview/dex-gen7.html (and related)
2. https://pokeapi.github.io/sprites/bulk.html

This script is a starter for bulk download / organization.
It does not redistribute copyrighted assets; run locally against your own legal copies or public sources.

Usage:
  python tools/download_pokemon_sprites.py --species oddish,pidgey --out graphics/pokemon/

Character sprites must be original designs (see docs/SPRITES_AND_ASSETS.md and tools/generate_character_sprite_stubs.py).
"""

import argparse
import json
import os
import urllib.request
from pathlib import Path

POKEAPI_BULK = "https://pokeapi.github.io/sprites/bulk.html"  # reference page
POKESPRITE_BASE = "https://raw.githubusercontent.com/msikma/pokesprite/master/"  # example; check license

def main():
    parser = argparse.ArgumentParser(description="Asterra Pokémon sprite pipeline")
    parser.add_argument("--species", help="Comma-separated species list (e.g. oddish,charmander)")
    parser.add_argument("--out", default="graphics/pokemon", help="Output directory")
    parser.add_argument("--source", choices=["pokeapi", "pokesprite"], default="pokeapi")
    args = parser.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    print("Asterra sprite pipeline")
    print(f"Sources: pokesprite (https://msikma.github.io/pokesprite/), PokéAPI bulk (https://pokeapi.github.io/sprites/bulk.html)")
    print(f"Output: {out}")
    print()
    print("NOTE: This is a stub. Implement actual download logic respecting licenses.")
    print("Pokémon sprites: use the two specified sites.")
    print("Character sprites: create original designs only (no FireRed reuse).")
    print()
    if args.species:
        species = [s.strip().lower() for s in args.species.split(",") if s.strip()]
        print(f"Would process: {species}")
        # Placeholder: write a mapping file
        mapping = {s: f"{s}.png" for s in species}
        (out / "sprite_mapping.json").write_text(json.dumps(mapping, indent=2))
        print("Wrote placeholder sprite_mapping.json")
    else:
        print("No species specified. Use --species to list targets.")

if __name__ == "__main__":
    main()
