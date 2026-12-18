# Complete Status — v11.3

## Built ROM (vanilla pret/pokefirered + overlay)

- Asterra display names on the region map (full official pixel map adaptation)
- Route 1, Route 2, Route 3, Route 4, Route 5, Route 6, Route 7, Route 11, Route 12, Route 13, Route 15, Route 16, Route 17, Route 18, Route 19, Route 22, Verdant Forest, Snowcrest Cave (Mt. Moon 1F), and Glacier Pass (Rock Tunnel 1F) land encounters (Gen-1 only)
- Professor Lyra / Aster Haven opening text plus expanded city and landmark text renames
- Gen I–IX starter tables and Nova's type-advantage picker installed as headers
- Eclipse Resonance / Amplification / Catalyst and Journey-style QoL flags installed, not yet called by the battle engine

## Region

`data/maps/asterra_map_headers.json` is the official pixel map: Aster Haven start, 55 connected maps, refined visual notes matching the provided image (central river bridges with plank styles and positions including Route 12, Celestia temple tiers and stair counts, Frostpeak snow gradients and multi-peak shapes, purple vortex layers and outer gradients, islands with dock angles and settlement interiors, desert dunes, forests with lake densities, gym interiors matching exteriors, residual full site chambers, coastal path and pond network details, Crystalwood/Duskwood/Azure/Desert Ruins/Glacier Pass interiors, remaining coastal and desert route edges, northern mountain approaches and residual summits, island dock details, gym interior details, Routes 5-7/12-13/15-19 refinements, residual legendary chamber ultra-precision, Route 8/9/10/14 edge details, coastal islets, residual chamber stair/snow/lake/vortex details).

The ROM still uses FireRed blocks under the new names until custom `layout.bin` files replace them.

## Parties and story

- Eight original gym leaders with mixed Gen 1–9 teams
- Elite Four and Champion Nova use mixed generations and Eclipse mechanics
- Nova never supports the player (lab battle, Route 1 race, later checks)
- Pokémon art from pokesprite and PokéAPI; character sheets in `graphics/characters/` are original
- Story stubs in `data/scripts/full_story_flow.md` cover full Eclipse Cycle locked to map landmarks

## Still required for a finished cartridge

1. Custom layouts and tilesets for the Asterra geometry
2. An expanded dex so Gen 2–9 parties can be linked
3. Indexed GBA sprites from the character sheets (the sheets are reference art, not 4bpp overworlds yet)
4. Battle-engine code for Resonance, Amplification, Gigantamax forms, and Catalysts
