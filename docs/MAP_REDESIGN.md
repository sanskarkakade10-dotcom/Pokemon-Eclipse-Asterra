# Full Map Redesign — Asterra vs FireRed Base

## Problem statement

The official Asterra Region pixel map is a **complete custom region**, not a reskin of Kanto.

- Larger landmass and different topology than stock FireRed maps.
- More distinct zones (Frostpeak range, Sunspire Desert, Azure Marshes, Duskwood, Black Eclipse Zone, two named islands, 19 routes, multiple cities/towns).
- Geometry, connections, and travel times do not map 1:1 onto Pallet → Viridian → Pewter → Cerulean → etc.

**Name-only overlays and partial connection stubs on existing Kanto map IDs will always feel like vanilla FireRed with different labels.** That is why earlier builds still read as the original game map.

## Design decision (locked)

1. **Source of truth** remains the provided official Asterra pixel map image.
2. **Do not** force Asterra geography into Kanto rectangle layout.
3. **Do** treat Asterra as a new region with its own map headers, connections, blockmaps, and warp graph.
4. FireRed / pret remains the engine; map *data* is expanded and replaced, not merely renamed.

## Implications for the ROM

| Area | Stock FireRed | Asterra target |
|------|---------------|----------------|
| Map count / sections | Fixed Kanto set | Expanded set of unique `MAP_*` IDs (already ~39 in headers) |
| Connections | Kanto graph | Full custom graph from pixel map (already validated 0 errors in tooling) |
| Blockmaps / layouts | Kanto geometry | New layouts sized and shaped for each Asterra zone |
| Region map / Town Map | Kanto image | Custom Asterra region map graphic matching the pixel map |
| Routes | 1–25 Kanto | Routes 1–19 as on the pixel map (plus island access) |
| Indoor maps | Kanto buildings | Original Aster Haven homes, Lyra lab, Gyms, ruins, etc. |
| Warps / elevators | Kanto | Custom warp tables driven by `asterra_map_headers.json` |

## Redesign phases (on this branch and forward)

### Phase A — Data model (in progress / next)
- Keep and strengthen `data/maps/asterra_map_headers.json` as the canonical graph (names, connections, zones, priority).
- Add explicit **layout size targets** (width × height in tiles) per map type so blockmap generators are not constrained to Kanto sizes.
- Document which maps are **outdoor**, **indoor**, **dungeon**, **endgame**.
- Mark every map as `geometry: "asterra_unique"` (not `kanto_overlay`).

### Phase B — Pret expansion requirements
- Expand `map_groups`, `map_headers`, `connections`, and related tables beyond stock counts (via pret decomp / expansion patches).
- New region map tileset + Town Map that shows Asterra, not Kanto.
- Warp and heal location tables keyed to Asterra map IDs.
- Overlay tooling must **inject real headers and connections**, not only string renames.

### Phase C — Layout generation
- Blockmap / layout stubs sized for:
  - Towns: compact but distinct (Aster Haven, Mirage, Iceveil, Twilight).
  - Cities: larger hubs (Eclipse Haven, Seabreeze, Harbor, Stormpeak, Aurora, Celestia).
  - Routes: longer corridors matching the pixel map distances.
  - Forests / marshes / desert: multi-screen exploration areas.
  - Black Eclipse Zone: large endgame layout with distinct visual language.
- Event placement and story scripts attach to these unique maps, not to remapped Kanto IDs.

### Phase D — Playable path priority
Order of concrete layout + script work (aligned with story):
1. Aster Haven + indoor (home, Lyra lab, Nova house)
2. Route 1
3. Eclipse Haven + Gym 1 (Aurelia)
4. Route 2 / Verdant approaches + Seabreeze path (Gym 2)
5. Celestia Highlands (Gym 3)
6. Harbor City path (Gym 4)
7. Remaining gyms, mountains, Black Eclipse Zone

## What stays the same

- Original Eclipse Cycle story.
- Competitive non-supportive rival Nova.
- Gen 1–9 starters and zone encounters (species expansion still required for Gen 2+).
- Eclipse mechanics (Resonance / Amplification / Catalysts).
- Pokémon sprites from pokesprite + PokéAPI bulk; original character sprites.
- Journey-inspired QoL (scaling, following, fast travel) adapted to Asterra.

## What changes

- Stop treating “overlay rename = done.”
- Every new map work assumes **unique Asterra geometry**.
- Roadmap and changelog treat full map redesign as a first-class workstream parallel to gym scripts.

## Immediate next commits on this branch

1. This document (`docs/MAP_REDESIGN.md`).
2. Header schema notes: layout size targets + `geometry: asterra_unique`.
3. Update `docs/ASTERRA_REGION.md` and roadmap to state explicitly that the region is larger than Kanto and requires expanded map tables.
4. Continue gym/story stubs only as **content** attached to the redesigned map graph, not as Kanto replacements.
