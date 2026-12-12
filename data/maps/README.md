# Asterra Map Data

Canonical, data-driven definition of the Asterra region (official pixel map).

## Files

| File | Purpose |
|------|---------|
| `asterra_map_headers.json` | Map headers, connections, zones, progression priority |
| `pret_map_registration.json` | **Pret registration catalog** — 70 map IDs, modes, layout symbols |
| `early_path_layouts.json` | **First playable slice** — Aster Haven → Route 1 → Eclipse Haven warps/events |
| `playable_layouts*.json` | Whole-region playable spawns/warps/indoors/gyms |
| `asterra_region_blockmaps_draft.json` | Draft dimensions / tilesets for all outdoor maps |
| `event_placements.json` | NPCs, trainers, warps, story hooks (generated) |
| `connection_validation.json` | Latest connection validation report (generated) |

## Tools

```bash
python tools/validate_map_connections.py
python tools/generate_event_placements.py
python tools/generate_map_blockmaps.py
python tools/generate_playable_layouts.py
python tools/generate_pret_map_registration.py
```

## Usage

1. Design / docs — headers + region doc are the geography source of truth.
2. **Pret registration** — catalog for expanding map tables (see `docs/PRET_MAP_REGISTRATION.md`).
3. **Early path** — implement Aster Haven → Route 1 → Eclipse Haven first.
4. Integration — expand pret map tables; do not force Kanto geometry long-term.

Geometry policy: **asterra_unique** (region larger than FireRed Kanto).

Do not commit full pret layout binaries or copyrighted assets here.
