#!/usr/bin/env python3
"""
Pokémon sprite pipeline for Asterra.

Sources (as specified):
1. https://msikma.github.io/pokesprite/overview/dex-gen7.html (and related pokesprite pages)
2. https://pokeapi.github.io/sprites/bulk.html

This script scaffolds organization and mapping. Actual bulk downloads must be run
locally respecting licenses of the source sites. Do not redistribute copyrighted
assets in the repository.

Usage:
  python tools/download_pokemon_sprites.py --species oddish,pidgey --out graphics/pokemon/
  python tools/download_pokemon_sprites.py --asterra-core  # uses regional early-game species
"""

import argparse
import json
from pathlib import Path

POKEAPI_BULK = "https://pokeapi.github.io/sprites/bulk.html"
POKESPRITE_OVERVIEW = "https://msikma.github.io/pokesprite/overview/dex-gen7.html"

# Representative early / mid-game species themed to Asterra zones (Gen 1-9 mix)
ASTERRA_CORE_SPECIES = [
    "oddish", "bellsprout", "nidoran-f", "nidoran-m", "spearow", "pidgey", "rattata",
    "sentret", "hoothoot", "ledyba", "spinarak", "chinchou",
    "zigzagoon", "wurmple", "lotad", "seedot", "taillow",
    "bidoof", "starly", "shinx", "buizel", "combee",
    "pidove", "patrat", "lillipup", "purrloin", "munna",
    "bunnelby", "fletchling", "scatterbug", "flabebe", "skiddo",
    "pikipek", "yungoos", "grubbin", "rockruff", "morelull",
    "skwovet", "rookidee", "blipbug", "nickit", "wooloo",
    "leechseed", "pawmi", "smoliv", "fidough", "nacli", "wattrel"
]

def main():
    parser = argparse.ArgumentParser(description="Asterra Pokémon sprite pipeline")
    parser.add_argument("--species", help="Comma-separated species list")
    parser.add_argument("--asterra-core", action="store_true", help="Use Asterra regional core species list")
    parser.add_argument("--out", default="graphics/pokemon", help="Output directory")
    parser.add_argument("--source", choices=["pokeapi", "pokesprite"], default="pokeapi")
    args = parser.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    print("Asterra sprite pipeline")
    print(f"Primary sources:")
    print(f"  - {POKESPRITE_OVERVIEW}")
    print(f"  - {POKEAPI_BULK}")
    print(f"Output: {out}")
    print()
    print("NOTE: Stub only. Implement download logic locally. Respect licenses.")
    print("Pokémon sprites: use the two specified sites.")
    print("Character sprites: original designs only (see tools/generate_character_sprite_prompts.py).")
    print()

    species = []
    if args.asterra_core:
        species = ASTERRA_CORE_SPECIES
        print(f"Using Asterra core species list ({len(species)} entries)")
    elif args.species:
        species = [s.strip().lower() for s in args.species.split(",") if s.strip()]
        print(f"Processing custom list: {species}")
    else:
        print("No species specified. Use --species or --asterra-core.")
        return

    mapping = {s: f"{s}.png" for s in species}
    (out / "sprite_mapping.json").write_text(json.dumps(mapping, indent=2))
    print(f"Wrote sprite_mapping.json with {len(mapping)} entries")

    # Placeholder README in output
    (out / "README.md").write_text(
        "# Pokémon Sprites (local)\n\n"
        "Generated mapping only. Download actual sprites from:\n"
        f"- {POKESPRITE_OVERVIEW}\n"
        f"- {POKEAPI_BULK}\n\n"
        "Convert to GBA-compatible indexed PNGs before pret integration.\n"
    )
    print("Wrote local README.md")

if __name__ == "__main__":
    main()
