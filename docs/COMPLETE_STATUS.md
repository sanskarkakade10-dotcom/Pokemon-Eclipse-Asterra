# Complete Status — v27.0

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
- `data/scripts/full_story_flow.md` v27.0 — pret-style stubs through endgame + post-game (Route 17 full Celestia Highlands temple multi-level approaches with exact stair counts and tree density clusters, deeper residual Celebi chambers, more specialized Gen 1-9 NPC Aces (Psychic, Fairy), Black Eclipse Zone full outer-to-inner vortex gradient with particle density layers and castle multi-tower heights and courtyard/throne room details, Route 16 full approaches with tree density clusters and path curvatures, more specialized Gen 1-9 NPC Aces (Dark, Ghost, Dragon), residual Giratina interruptions at castle throne room and inner vortex, Duskwood full edge paths and lake approaches with precise tree density clusters and path curvatures, Twilight Town dusk-palette building orientations and lighthouse approaches with exact building cluster details, Route 18 full Duskwood-to-Twilight paths and Route 19 coastal extensions with lighthouse and boardwalk details, more specialized Gen 1-9 NPC Aces (Dark, Ghost, Poison), residual Darkrai interruptions at Duskwood lake center and residual sites, Seabreeze City lighthouse and coastal building approaches with precise dock and building cluster details, Route 11 full coastal path with lighthouse approaches and path curvatures, Verdant Forest central lake boardwalks through thick tree densities, Crystalwood Forest large lake northern perimeter with boardwalk densities, more specialized Gen 1-9 NPC Aces (Water, Grass, Bug), residual Celebi interruptions at Celestia temple inner chambers, Iceveil Town snow-adjacent building clusters and homes with precise snow gradients, Glacier Pass full ice bridge approaches and snow density variations, Route 13 Crystalwood/Glacier edge and Route 15 Frostpeak foothills with path curvatures, more specialized Gen 1-9 NPC Aces (Ice, Rock, Flying), residual Rayquaza interruptions at peak summits, Harbor City multi-building docks and industrial layouts with precise dock plank styles and building clusters, Route 3 full coastal path with lighthouse approaches and path curvatures, more specialized Gen 1-9 NPC Aces (Steel, Water), residual interruptions at coastal residual sites, Aurora City forest-adjacent warm roof building clusters and Route 14 full west-coast forest approaches with path curvatures and tree densities, more specialized Gen 1-9 NPC Aces (Fire, Flying, Normal), residual Darkrai interruptions at Duskwood lake edges and residual sites, Tidefall/Mistral full settlement interiors, precise dock angles, Water/Flying Aces, coastal islets, residual site edges, Frostpeak multi-peak snow gradients, Snowcrest Cave full chambers, Glacier Pass ice bridges, Ice/Rock/Flying Aces, residual Rayquaza, Sunspire Desert dunes, Desert Ruins multi-level, Ground/Rock Aces, Azure Marshes boardwalks, Emerald Grove ponds, Water/Grass Aces, Celestia Highlands temple multi-level approaches, residual Celebi chambers, Psychic/Fairy Aces, residual chambers, rematches, Eclipse Arena)
- Character sprite specs; Pokémon sprite pipeline (pokesprite + PokéAPI bulk)

## Still required for a finished cartridge

1. Custom layouts and tilesets for Asterra geometry
2. Expanded dex so Gen 2–9 parties link
3. Indexed GBA sprites from character sheets
4. Battle-engine code for Resonance, Amplification, Gigantamax, Catalysts
5. Safe full landmark display-name renames (region_map.c dungeon symbol generation or patch)
