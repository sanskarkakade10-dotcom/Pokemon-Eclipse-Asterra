# Asterra Map Data

Canonical, data-driven definition of the Asterra region (official pixel map).

## Files

| File | Purpose |
|------|---------|
| `asterra_map_headers.json` | Map headers, connections, zones, progression priority |
| `playable_layouts.json` | **Playable layouts** — spawns, warps, indoors, gyms (whole region) |
| `asterra_region_blockmaps_draft.json` | Draft dimensions / tilesets for all outdoor maps |
| `event_placements.json` | NPCs, trainers, warps, story hooks (generated) |
| `connection_validation.json` | Latest connection validation report (generated) |

## Tools

```bash
python tools/validate_map_connections.py   # check bidirectional links
python tools/generate_event_placements.py  # rebuild event_placements.json
python tools/generate_map_blockmaps.py     # rebuild draft blockmaps
python tools/generate_playable_layouts.py  # rebuild playable_layouts.json
```

## Usage

1. Design / docs — headers + region doc are the geography source of truth.
2. **Playable layouts** — whole-region outdoor + indoor warps/spawns for pret integration.
3. Generators — feed pret stubs and overlay scripts.
4. Integration — expand pret map tables; do not force Kanto geometry.

## Naming

Design-time symbols use `MAP_` prefix (e.g. `MAP_ASTER_HAVEN`). Numeric IDs and pret layout linkages are assigned at ROM integration time.

Geometry policy: **asterra_unique** (region larger than FireRed Kanto).

Do not commit full pret layout binaries or copyrighted assets here.
