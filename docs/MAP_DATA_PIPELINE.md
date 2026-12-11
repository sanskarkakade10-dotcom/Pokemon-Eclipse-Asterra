# Asterra map data pipeline (v2.8)

## Source of truth

- Official Asterra Region pixel map (visual)
- `data/maps/asterra_map_headers.json` (structured)

## Workflow

```bash
# 1. Fix any missing reverse links
python tools/fix_map_connections.py

# 2. Validate (expect 0 errors, 0 warnings)
python tools/validate_map_connections.py

# 3. Generate event placements (NPCs, trainers, warps, story hooks)
python tools/generate_event_placements.py

# 4. Generate sample blockmap metadata
python tools/generate_map_blockmaps.py
```

## Outputs

| File | Description |
|------|-------------|
| `connection_validation.json` | Validation report |
| `event_placements.json` | Events for all 39 maps |
| `sample_blockmaps.json` | Dimensions, tilesets, connection notes |

## Key story placements (already defined in generator)

- **Aster Haven**: Mom, Prof. Lyra, Nova first meet, lab warp, Route 1 exit
- **Route 1**: Beginner trainers, Umbra foreshadow, Eclipse environmental clue
- **Eclipse Haven**: Gym 1, warps to Route 1 / 2 / 12
- **Celestia Highlands**: Temple keeper, midgame Eclipse lore
- **Desert Ruins**: Ancient Eclipse artifact clue
- **Black Eclipse Zone**: Team Umbra climax, legendary slot

## Connection status (after fix script)

- 39 maps
- 84 directed connections
- Bidirectional graph validated with 0 errors / 0 warnings

## Next

- Commit generated JSON after running the pipeline on a clean tree
- Begin custom pret layouts (replace Kanto geometry)
- Wire event scripts to these placement IDs
