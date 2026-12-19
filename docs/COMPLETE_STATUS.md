# Complete Status — v11.9

## Built ROM (vanilla pret/pokefirered + overlay) — CI green

- Asterra **town/city** display names on the region map (Aster Haven, Eclipse Haven, Seabreeze, Aurora, Harbor, Twilight, Stormpeak, Iceveil, Celestia Highlands, Mirage Town, Black Eclipse Zone)
- Route 1, Route 2, Verdant Forest land encounters (Gen-1 only)
- Gen I–IX starter tables and Nova's type-advantage picker installed as headers
- Eclipse Resonance / Amplification / Catalyst and Journey-style QoL flags installed, not yet called by the battle engine
- **Build GBA succeeds** (run 349) by leaving dungeon/landmark sections that are hard-coded in `region_map.c` with their original names

## Region

`data/maps/asterra_map_headers.json` remains the official pixel map design: Aster Haven start, 55 connected maps, refined visual notes matching the provided image. Full landmark display renames are design-complete in headers; ROM overlay applies them when the region-map symbol pipeline can support it without breaking the dungeon table.

The ROM still uses FireRed blocks under the new town names until custom `layout.bin` files replace them.

## Parties and story

- Eight original gym leaders with mixed Gen 1–9 teams
- Elite Four and Champion Nova use mixed generations and Eclipse mechanics
- Nova never supports the player (lab battle, Route 1 race, later checks)
- Pokémon art from pokesprite and PokéAPI; character sheets in `graphics/characters/` are original
- Story stubs in `data/scripts/full_story_flow.md` cover full Eclipse Cycle locked to map landmarks

## Still required for a finished cartridge

1. Custom layouts and tilesets for the Asterra geometry
2. An expanded dex so Gen 2–9 parties can be linked
3. Indexed GBA sprites from the character sheets
4. Battle-engine code for Resonance, Amplification, Gigantamax forms, and Catalysts
5. Full landmark display-name renames once region_map.c dungeon symbols are generated or patched safely
