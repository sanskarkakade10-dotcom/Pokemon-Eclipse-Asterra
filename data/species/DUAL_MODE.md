# Species dual mode

## Mode A — Stock pret/FireRed (default, builds today)

- Overlay wild tables and trainer injector use **Gen 1 SPECIES_*** only.
- Starter headers list Gen I–IX National Dex IDs for future menus; only Gen I can be given without expansion.
- Higher-gen design names in trainer JSON are marked `/* EXPAND */` or substituted (e.g. Scyther for Scizor).

## Mode B — Expanded dex base

When building against a Gen 1–9 capable tree:

1. Point encounters at `data/encounters/asterra_zone_encounters.json`.
2. Regenerate trainers with `tools/generate_pret_trainers.py` and map all SPECIES_*.
3. Enable starter sets from `src/starter_system/starter_sets.h` for all gens.
4. Pull sprites via `tools/download_pokemon_sprites.py --asterra-core --starters`.

See `asterra_species_expansion.json` for zone priority lists.
