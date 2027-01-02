# v2.6 — Real pret integration

This is the first release that **changes the playable GBA ROM**.

## What changes in-game

1. **Map names** (location banner when you enter an area)
   - Pallet Town → **ASTER HAVEN**
   - Viridian City → **ECLIPSE HAVEN**
   - Viridian Forest → **VERDANT FOREST**
   - Pewter City → **SEABREEZE CITY**
   - Cerulean City → **HARBOR CITY**
   - Lavender Town → **TWILIGHT TOWN**
   - Vermilion City → **STORMPEAK CITY**
   - Celadon City → **CELESTIA HIGHLANDS**
   - Fuchsia City → **MIRAGE TOWN**
   - Saffron City → **AURORA CITY**
   - Cinnabar Island → **TIDEFALL ISLAND**
   - Indigo Plateau → **BLACK ECLIPSE ZONE**

2. **Route 1 wild encounters**
   - No longer only Pidgey / Rattata.
   - Adds Oddish, Bellsprout, Nidoran♀/♂, Spearow (all Gen 1 species already in FireRed).

3. **Opening area text** (where `text.inc` exists)
   - "Pallet Town" → "Aster Haven"
   - "Professor Oak" → "Professor Lyra"

## How it works

CI clones pret/pokefirered, runs `tools/apply_asterra_overlay.sh`, then builds.
The overlay edits:

- `src/data/region_map/region_map_sections.json`
- `src/data/wild_encounters.json`
- optional `data/maps/PalletTown/text.inc` and lab text

## Limits (honest)

- Map **layouts** are still Kanto geometry (towns look like Pallet/Viridian).
- Full Gen 2–9 species need a species expansion (not in this patch).
- Rival is not yet fully renamed to Nova in every string.
- Mega / Dynamax / Z-Moves are design-only until engine work lands.

This patch is the first step so the game **feels different** when you walk around and battle on Route 1.
