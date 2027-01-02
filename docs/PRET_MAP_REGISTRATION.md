# Pret Map Registration — Asterra

## Goal

Register all **70** Asterra playable maps (39 outdoor + 31 indoor) into pret/pokefirered so the ROM can load Asterra-unique layouts instead of only renaming Kanto.

## Policy

`asterra_unique` — region is larger than FireRed Kanto. Long-term: **expand** map tables, do not keep Pallet-sized geometry.

## Phases

### Phase A — Registration (this commit)
- Catalog every map ID, layout symbol, size, and registration mode
- Define early-path priority (Aster Haven → Route 1 → Eclipse Haven + indoors/gym)
- Overlay continues mapsec **name** renames for banners

### Phase B — Early path layouts
- Concrete warp/spawn/event tables in `data/maps/early_path_layouts.json`
- Wire into pret `map.json` / layout stubs when `build/pokefirered` is present

### Phase C — Full expand
- New map groups for maps with no Kanto equivalent
- Replace transitional overlays with true Asterra layouts
- Custom mapsec IDs + region map graphic

## Counts

| Category | Count |
|----------|-------|
| Outdoor | 39 |
| Indoor | 31 |
| Total | 70 |
| Transition overlay (temporary) | ~28 outdoor |
| Must expand new | ~42 (indoors + unique zones) |

## Early path (implement first)

1. `MAP_ASTER_HAVEN` (+ player home, Nova home, Lyra lab, center, mart)
2. `MAP_ROUTE1`
3. `MAP_ECLIPSE_HAVEN` (+ center, mart, Aurelia gym)

Start spawn: Aster Haven (8, 16) outside player home.

## Files

| File | Role |
|------|------|
| `data/maps/pret_map_registration.json` | Full ID registration catalog |
| `data/maps/early_path_layouts.json` | First playable slice detail |
| `tools/generate_pret_map_registration.py` | Regenerator |
| `tools/apply_asterra_overlay.sh` | Still applies mapsec/encounter/Nova overlays |

## Pret files to extend

- map constants / map_groups
- region_map_sections.json (labels + future custom sections)
- layouts.json
- per-map map.json + warp events
- heal locations → Aster Haven Pokémon Center

## Honest limits

Until layout binaries exist in pret, the **built ROM** still uses Kanto geometry with Asterra names. Registration data is the contract for replacing that geometry.
