# Asterra Map Data

Canonical, data-driven definition of the Asterra region (official pixel map).

## FINAL blockmaps (v5.0)

| File | Purpose |
|------|---------|
| `blockmaps/index.json` | FINAL index — 39 maps, sizes, validation |
| `blockmaps/maps/*.json` | Per-map full tile grids (`rows`) |
| `blockmaps/manifest.json` | Manifest pointer |
| `asterra_region_blockmaps.json` | Full region dump (via generator) |
| `asterra_region_blockmaps_draft.json` | **SUPERSEDED** |

**Geometry:** `asterra_unique` — larger than Kanto.  
**Status:** FINAL. 0 connection errors.  
**Docs:** `docs/BLOCKMAPS_FINAL.md`

```bash
python3 tools/generate_map_blockmaps.py   # regenerate all FINAL grids
```

## Other files

| File | Purpose |
|------|---------|
| `asterra_map_headers.json` | Headers, connections, zones, priority |
| `pret_map_registration.json` | Pret ID registration catalog |
| `early_path_layouts.json` | First playable slice warps/events |
| `pret_stubs/` | pret-compatible map.json stubs |
| `playable_layouts*.json` | Spawns, indoor warps, gyms |

Geometry policy: **asterra_unique**. Do not force Kanto dimensions.
