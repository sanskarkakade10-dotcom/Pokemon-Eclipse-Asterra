# Playable Layouts — Full Asterra Region

**Version:** 4.2-playable  
**Outdoor maps:** 39  
**Indoor maps:** 31  
**Total:** 70  
**Start:** `MAP_ASTER_HAVEN` (outside player home)

## What “playable layout” means

Each map has:

- Fixed `asterra_unique` width × height (larger than Kanto)
- Player spawn tile
- Map-connection warps with **paired arrival coordinates** (walk between maps)
- Door warps into Pokémon Centers, Marts, homes, lab, and Gyms
- Landmarks (buildings, gyms, temple, docks, eclipse citadel)
- Collision policy notes for pret metatile work

Data file: `data/maps/playable_layouts.json`

## Size policy

| Type | Size (tiles) |
|------|----------------|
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
| Indoor room | 20×14 |
| Gym interior | 24×18 |
| Lyra Lab | 24×16 |

## Outdoor maps (priority order)

| Pri | ID | Name | Size | Warps |
|-----|-----|------|------|-------|
| 1 | MAP_ASTER_HAVEN | Aster Haven | 32×24 | connections + home/lab/center/mart |
| 1 | MAP_ROUTE1 | Route 1 | 48×24 | E/W connections |
| 2 | MAP_ECLIPSE_HAVEN | Eclipse Haven | 40×32 | routes + Gym 1 + center/mart |
| 3 | MAP_ROUTE2 | Route 2 | 48×24 | |
| 3 | MAP_VERDANT_FOREST | Verdant Forest | 44×36 | |
| 3 | MAP_ROUTE11 | Route 11 | 48×24 | |
| 4 | MAP_ROUTE12 | Route 12 | 48×24 | |
| 4 | MAP_SEABREEZE_CITY | Seabreeze City | 40×32 | Gym 2 |
| 4 | MAP_CRYSTALWOOD_FOREST | Crystalwood Forest | 44×36 | |
| 4 | MAP_SUNSPIRE_DESERT | Sunspire Desert | 48×32 | |
| 4 | MAP_DESERT_RUINS | Desert Ruins | 32×32 | |
| 4 | MAP_MIRAGE_TOWN | Mirage Town | 32×24 | |
| 4 | MAP_AZURE_MARSHES | Azure Marshes | 42×32 | |
| 4 | MAP_ROUTE4 / 5 | Desert routes | 48×24 | |
| 5 | MAP_CELESTIA_HIGHLANDS | Celestia Highlands | 40×32 | Gym 3 |
| 5 | MAP_HARBOR_CITY | Harbor City | 40×32 | Gym 4 |
| 5 | MAP_AURORA_CITY | Aurora City | 40×32 | Gym 8 |
| 5 | MAP_EMERALD_GROVE + Routes 3/6/7/14/19 | | |
| 6 | MAP_DUSKWOOD / TWILIGHT_TOWN | | Gym 7 |
| 6 | MAP_ICEVEIL_TOWN / GLACIER_PASS | | Gym 5 |
| 7 | MAP_STORMPEAK_CITY | | Gym 6 |
| 7 | MAP_SNOWCREST_CAVE / FROSTPEAK / Routes 15/18 | | |
| 8 | MAP_ROUTE16 / islands | | |
| 10 | MAP_BLACK_ECLIPSE_ZONE | Black Eclipse Zone | 48×40 | citadel landmark |

## Indoor maps

### Story (Aster Haven)
- `MAP_ASTER_HAVEN_PLAYER_HOME`
- `MAP_ASTER_HAVEN_NOVA_HOME`
- `MAP_ASTER_HAVEN_LYRA_LAB` (starter table landmark)

### Facilities
- Every town/city: `{MAP}_POKECENTER`, `{MAP}_MART`

### Gyms (8)
| Leader | Badge | Map ID | Parent city |
|--------|-------|--------|-------------|
| Aurelia | Tide Badge | MAP_ECLIPSE_HAVEN_GYM | Eclipse Haven |
| Maren | Gale Badge | MAP_SEABREEZE_CITY_GYM | Seabreeze City |
| Solene | Astral Badge | MAP_CELESTIA_HIGHLANDS_GYM | Celestia Highlands |
| Kael | Anchor Badge | MAP_HARBOR_CITY_GYM | Harbor City |
| Frost | Glacier Badge | MAP_ICEVEIL_TOWN_GYM | Iceveil Town |
| Vesper | Tempest Badge | MAP_STORMPEAK_CITY_GYM | Stormpeak City |
| Liora | Dusk Badge | MAP_TWILIGHT_TOWN_GYM | Twilight Town |
| Helios | Dawn Badge | MAP_AURORA_CITY_GYM | Aurora City |

## Early playable path

1. Player home → Aster Haven outdoor  
2. Lyra Lab (Gen 1–9 starters) → competitive Nova  
3. Route 1 → Eclipse Haven → Gym 1 (Aurelia)  
4. West to Seabreeze → Gym 2 (Maren)  
5. Highlands → Gym 3 (Solene)  
6. Harbor → Gym 4 (Kael)  
7. Remaining gyms → Black Eclipse Zone  

## Integration notes

- Coordinates are tile-based from top-left (0,0).
- Map connections use edge warps with paired `target_x` / `target_y` (0 missing arrivals in generator check).
- Indoor doors return to outdoor door tiles.
- Expand pret `map_groups` / `map_headers` to register all 70 IDs.
- Convert landmarks to metatile placements and event scripts.
- This is the **playable definition layer** for the whole region (not final binary metatile blobs).

See also: `docs/MAP_REDESIGN.md`, `docs/BLOCKMAP_DRAFT.md`, `data/maps/playable_layouts.json`.
