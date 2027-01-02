# Asterra Region — Draft Blockmap Overview

**Version:** 4.1-draft

**Policy:** asterra_unique — region is larger than FireRed Kanto; do not force Kanto dimensions

**Map count:** 39

**Starting map:** MAP_ASTER_HAVEN

## Tile legend

- `0` = wall/border
- `1` = grass/floor
- `2` = path
- `3` = water
- `4` = tree/dense
- `5` = sand
- `6` = rock
- `7` = snow/ice
- `8` = building
- `9` = warp/door
- `10` = eclipse_special

## Maps by priority

| Priority | ID | Name | Type | Size (W×H) | Zone |
|----------|----|------|------|------------|------|
| 1 | `MAP_ASTER_HAVEN` | Aster Haven | town | 32×24 | central_spine |
| 1 | `MAP_ROUTE1` | Route 1 | route | 48×24 | central_spine |
| 2 | `MAP_ECLIPSE_HAVEN` | Eclipse Haven | city | 40×32 | central_spine |
| 3 | `MAP_ROUTE2` | Route 2 | route | 48×24 | central_spine |
| 3 | `MAP_ROUTE11` | Route 11 | route | 48×24 | western_forests |
| 3 | `MAP_VERDANT_FOREST` | Verdant Forest | forest | 44×36 | western_forests |
| 4 | `MAP_ROUTE12` | Route 12 | route | 48×24 | central_spine |
| 4 | `MAP_CRYSTALWOOD_FOREST` | Crystalwood Forest | forest | 44×36 | western_forests |
| 4 | `MAP_SEABREEZE_CITY` | Seabreeze City | city | 40×32 | western_forests |
| 4 | `MAP_SUNSPIRE_DESERT` | Sunspire Desert | desert | 48×32 | southern_desert |
| 4 | `MAP_DESERT_RUINS` | Desert Ruins | ruins | 32×32 | southern_desert |
| 4 | `MAP_MIRAGE_TOWN` | Mirage Town | town | 32×24 | southern_desert |
| 4 | `MAP_ROUTE4` | Route 4 | route | 48×24 | southern_desert |
| 4 | `MAP_ROUTE5` | Route 5 | route | 48×24 | southern_desert |
| 4 | `MAP_AZURE_MARSHES` | Azure Marshes | marsh | 42×32 | eastern_wetlands |
| 5 | `MAP_CELESTIA_HIGHLANDS` | Celestia Highlands | city | 40×32 | central_spine |
| 5 | `MAP_ROUTE13` | Route 13 | route | 48×24 | western_forests |
| 5 | `MAP_AURORA_CITY` | Aurora City | city | 40×32 | northwest_coast |
| 5 | `MAP_ROUTE14` | Route 14 | route | 48×24 | northwest_coast |
| 5 | `MAP_EMERALD_GROVE` | Emerald Grove | forest | 44×36 | southern_lowlands |
| 5 | `MAP_ROUTE6` | Route 6 | route | 48×24 | southern_lowlands |
| 5 | `MAP_ROUTE7` | Route 7 | route | 48×24 | southern_lowlands |
| 5 | `MAP_HARBOR_CITY` | Harbor City | city | 40×32 | eastern_wetlands |
| 5 | `MAP_ROUTE3` | Route 3 | route | 48×24 | eastern_wetlands |
| 5 | `MAP_ROUTE19` | Route 19 | route | 48×24 | eastern_wetlands |
| 6 | `MAP_DUSKWOOD` | Duskwood | forest | 44×36 | eastern_wetlands |
| 6 | `MAP_TWILIGHT_TOWN` | Twilight Town | town | 32×24 | eastern_wetlands |
| 6 | `MAP_ROUTE17` | Route 17 | route | 48×24 | eastern_wetlands |
| 6 | `MAP_ICEVEIL_TOWN` | Iceveil Town | town | 32×24 | northern_mountains |
| 6 | `MAP_GLACIER_PASS` | Glacier Pass | route | 48×24 | northern_mountains |
| 7 | `MAP_SNOWCREST_CAVE` | Snowcrest Cave | cave | 36×30 | northern_mountains |
| 7 | `MAP_FROSTPEAK_MOUNTAINS` | Frostpeak Mountains | mountain | 40×32 | northern_mountains |
| 7 | `MAP_STORMPEAK_CITY` | Stormpeak City | city | 40×32 | northern_mountains |
| 7 | `MAP_ROUTE15` | Route 15 | route | 48×24 | northern_mountains |
| 7 | `MAP_ROUTE18` | Route 18 | route | 48×24 | eastern_wetlands |
| 8 | `MAP_ROUTE16` | Route 16 | route | 48×24 | black_eclipse |
| 8 | `MAP_TIDEFALL_ISLAND` | Tidefall Island | island | 28×24 | islands |
| 8 | `MAP_MISTRAL_ISLE` | Mistral Isle | island | 28×24 | islands |
| 9–10 | `MAP_BLACK_ECLIPSE_ZONE` | Black Eclipse Zone | endgame | 48×40 | black_eclipse |

## Size policy (vs FireRed)

| Type | Asterra draft (tiles) | Typical stock FR |
|------|----------------------|------------------|
| Town | 32×24 | ~20×18 |
| City | 40×32 | ~20–30 |
| Route | 48×24 | ~30–40 |
| Forest | 44×36 | smaller |
| Endgame | 48×40 | N/A |

## Data file

Full per-map metadata (ascii_preview, tile_counts, connections, geometry flag):
`data/maps/asterra_region_blockmaps_draft.json`

Regenerate complete `sample_grid` arrays:
```bash
python3 tools/generate_map_blockmaps.py --full
```

## Notes

- All layouts use `geometry: asterra_unique`.
- Drafts for pret metatile conversion — not final art.
- Connection edges marked with warp markers (tile 9).
- Zone themes: water for ports, sand/rock for desert, ice for caves, eclipse core for Black Eclipse Zone.
