# Asterra Encounter Data

## Files

| Path | Purpose |
|------|---------|
| `asterra_zone_encounters.json` | Master zone tables (ecological zones from official pixel map) |
| `by_map/` | Generated per-map tables + pret stubs |
| `encounter_index.json` | Index of map → zone → file |

## Zones (official map)

- **central_spine** — Aster Haven, Route 1, Eclipse Haven, Route 12/2, Celestia approaches
- **western_forests** — Verdant Forest, Crystalwood, Routes 11/13
- **northwest_coast** — Aurora, Seabreeze approaches, Route 14
- **southern_desert** — Sunspire, Desert Ruins, Mirage, Routes 4–5
- **southern_lowlands** — Emerald Grove, Routes 6–7
- **eastern_wetlands** — Azure Marshes, Duskwood, Harbor/Twilight, Routes 3/17–19
- **northern_mountains** — Frostpeak, Iceveil, Glacier Pass, Snowcrest, Stormpeak, Route 15
- **black_eclipse** — Route 16, Black Eclipse Zone (endgame)
- **islands** — Tidefall Island, Mistral Isle

## Generations

- Early routes emphasize Gen 1–3 for FireRed base compatibility.
- Gen 4–9 species are listed for design completeness; they need species expansion in pret before they appear in a stock FireRed build.
- Overlay currently injects Gen 1–3 sets that the base ROM already supports.

## Generate

```bash
python tools/generate_zone_encounters.py
python tools/generate_zone_encounters.py --map MAP_ROUTE1
```

## Integration

`tools/apply_asterra_overlay.sh` (v2.6+) already rewrites Route 1 land encounters.
Later overlay versions should pull from `by_map/*.json` for additional routes.
