# Complete Status — v28.0

## Built ROM (vanilla pret/pokefirered + overlay) — CI green

- Asterra **town/city** display names on the region map (Aster Haven, Eclipse Haven, Seabreeze, Aurora, Harbor, Twilight, Stormpeak, Iceveil, Celestia Highlands, Mirage Town, Black Eclipse Zone)
- Route 1, Route 2, Verdant Forest land encounters (Gen-1 only)
- Gen I–IX starter tables and Nova type-advantage picker as headers
- Eclipse Resonance / Amplification / Catalyst and Journey-style QoL flags installed (not yet in battle engine)
- **Build GBA succeeds** by leaving dungeon/landmark sections hard-coded in `region_map.c` with original names

## Design (complete in repo data)

- `data/maps/asterra_map_headers.json` — official pixel map (55 maps, start Aster Haven)
- Full landmark names, connections, visual notes locked to the provided map image
- Eight gym leaders, Elite Four, Champion Nova, Umbra — mixed Gen 1–9 teams
- `data/scripts/full_story_flow.md` v28.0 — pret-style stubs through endgame + post-game (Black Eclipse Zone full vortex gradient refinements with particle density layers and multi-tower heights, deeper residual Giratina chambers, more specialized Gen 1-9 NPC Aces (Dark, Ghost, Dragon), Route 17 full Celestia Highlands temple multi-level approaches with exact stair counts and tree density clusters, deeper residual Celebi chambers, more specialized Gen 1-9 NPC Aces (Psychic, Fairy), and all prior content)
- Character sprite specs; Pokémon sprite pipeline (pokesprite + PokéAPI bulk)

## Still required for a finished cartridge

1. Custom layouts and tilesets for Asterra geometry
2. Expanded dex so Gen 2–9 parties link
3. Indexed GBA sprites from character sheets
4. Battle-engine code for Resonance, Amplification, Gigantamax, Catalysts
5. Safe full landmark display-name renames (region_map.c dungeon symbol generation or patch)
