# Asterra Region Blockmaps — FINAL

**Status:** FINAL (v5.0)  
**Geometry:** `asterra_unique` (larger than FireRed Kanto)  
**Maps:** 39 outdoor  
**Validation:** bidirectional connections OK, 0 errors

## Locked sizes

| Type | Size |
|------|------|
| Town | 32×24 |
| City | 40×32 |
| Route | 48×24 |
| Forest | 44×36 |
| Marsh | 42×32 |
| Desert | 48×32 |
| Cave | 36×30 |
| Mountain | 40×32 |
| Island | 28×24 |
| Endgame | 48×40 |

## Tile legend (row encoding)

| Char | ID | Meaning |
|------|-----|---------|
| `#` | 0 | border/wall |
| `.` | 1 | grass/floor |
| `=` | 2 | path |
| `~` | 3 | water |
| `T` | 4 | tree |
| `:` | 5 | sand |
| `R` | 6 | rock |
| `*` | 7 | snow/ice |
| `B` | 8 | building |
| `D` | 9 | door/warp |
| `X` | 10 | eclipse special |

## Files

| File | Role |
|------|------|
| `data/maps/blockmaps/index.json` | FINAL index (all maps, no row grids) |
| `data/maps/blockmaps/zone_*.json` | Per-zone packs with full `rows` grids |
| `tools/generate_map_blockmaps.py` | Regenerator |
| `data/maps/asterra_region_blockmaps_draft.json` | **Superseded** — use blockmaps/ instead |

## Features per map

- Unique width × height
- Bidirectional connections with border openings
- Path spine (walkable)
- Town/city buildings + doors
- Aster Haven: player home, Nova home, Lyra lab doors
- Gym cities: gym building + door
- Zone terrain (forest trees, desert sand, snow, marsh water, eclipse core)

## Start

`MAP_ASTER_HAVEN` — first playable outdoor map.

Regenerate: `python3 tools/generate_map_blockmaps.py`
