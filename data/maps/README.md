# Asterra Map Data

Canonical, data-driven definition of the Asterra region (official pixel map).

## Files

| File | Purpose |
|------|---------|
| `asterra_map_headers.json` | Map headers, connections, zones, progression priority |
| `event_placements.json` | NPCs, trainers, warps, story hooks (generated) |
| `sample_blockmaps.json` | Sample tile grids / dimensions / tilesets (generated) |
| `connection_validation.json` | Latest connection validation report (generated) |

## Tools

```bash
python tools/validate_map_connections.py   # check bidirectional links
python tools/generate_event_placements.py  # rebuild event_placements.json
python tools/generate_map_blockmaps.py     # rebuild sample_blockmaps.json
```

## Usage

1. Design / docs — headers + region doc are the geography source of truth.
2. Generators — feed pret stubs and overlay scripts.
3. Integration — map names already overlaid in v2.6/v2.7; layouts remain provisional until custom blockmaps replace Kanto geometry.

## Naming

Design-time symbols use `MAP_` prefix (e.g. `MAP_ASTER_HAVEN`). Numeric IDs and pret layout linkages are assigned at ROM integration time.

Do not commit full pret layout binaries or copyrighted assets here.
