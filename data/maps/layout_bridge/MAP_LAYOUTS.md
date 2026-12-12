# MAP_LAYOUTS — binary conversion checklist

Starting map: **MAP_ASTER_HAVEN**

Run `python3 tools/generate_layout_bridge.py` after editing headers/blockmaps to refresh `layouts.json`.

Default Asterra-unique sizes: towns 32×24, cities 40×32, routes 48×24, forests 44×36, endgame 48×40 (overridden when blockmap JSON provides width/height).

## Binary steps

1. Author/assign tilesets per zone (town, forest, desert, ice, eclipse).
2. Convert blockmap grids under `data/maps/blockmaps/maps/` → metatile maps.
3. Run gbagfx / pret map build to produce layout.bin.
4. Point each pret map header at the matching `LAYOUT_*`.
5. Rebuild ROM; verify warps from playable_layouts JSON.
