# pret map.json stubs — Early Path

Pret-compatible `map.json` templates for the first playable slice.

## Maps (11)

| Folder | ID | Size |
|--------|-----|------|
| `AsterHaven` | `MAP_ASTER_HAVEN` | 32×24 |
| `Route1` | `MAP_ROUTE1` | 48×24 |
| `EclipseHaven` | `MAP_ECLIPSE_HAVEN` | 40×32 |
| `AsterHaven_PlayerHome` | `MAP_ASTER_HAVEN_PLAYER_HOME` | 20×14 |
| `AsterHaven_NovaHome` | `MAP_ASTER_HAVEN_NOVA_HOME` | 20×14 |
| `AsterHaven_LyraLab` | `MAP_ASTER_HAVEN_LYRA_LAB` | 24×16 |
| `AsterHaven_PokemonCenter` | `MAP_ASTER_HAVEN_POKECENTER` | 20×14 |
| `AsterHaven_Mart` | `MAP_ASTER_HAVEN_MART` | 20×14 |
| `EclipseHaven_PokemonCenter` | `MAP_ECLIPSE_HAVEN_POKECENTER` | 20×14 |
| `EclipseHaven_Mart` | `MAP_ECLIPSE_HAVEN_MART` | 20×14 |
| `EclipseHaven_Gym` | `MAP_ECLIPSE_HAVEN_GYM` | 24×18 |

## How to use with pret/pokefirered

1. Expand stubs: `python3 tools/generate_early_path_map_stubs.py`
2. Copy each folder under `build/pokefirered/data/maps/` (or merge into Pallet/Viridian during transition).
3. Add layout entries from `layouts_early_path.json` into `data/layouts/layouts.json`.
4. Register maps from `map_groups_early_path.json` into `data/maps/map_groups.json`.
5. Generate real `map.bin` / `border.bin` from Asterra blockmaps.
6. Replace temporary tilesets when Asterra art is ready.

## Format

Matches pret/pokefirered `map.json`:
- `id`, `name`, `layout`, `music`, `region_map_section`
- `connections` (direction: up/down/left/right)
- `object_events`, `warp_events`, `coord_events`, `bg_events`

`_asterra` metadata is ignored by pret tools; it stores unique sizes and spawn.

## Warp graph

```
PlayerHome ──┐
NovaHome ────┼── AsterHaven ── Route1 ── EclipseHaven ── Gym (Aurelia)
LyraLab ─────┤                      │
Center/Mart ─┘                      ├── Center/Mart
```

Start: `MAP_ASTER_HAVEN` spawn (8, 16).

See also: `docs/PRET_MAP_REGISTRATION.md`, `data/maps/early_path_layouts.json`.
