# Pret hooks for Asterra layouts

- Map names: already applied via `apply_asterra_overlay.sh` mapsec renames.
- Geometry: replace Kanto layout references in pret map headers with LAYOUT_* from layouts.json.
- Early path stubs: `data/maps/pret_stubs/` (Aster Haven cluster).
- Registration: `data/maps/pret_map_registration.json`.
- Until binaries exist, ROM walkable space remains Kanto-shaped under Asterra names.

## Binary steps

1. Author/assign tilesets per zone (town, forest, desert, ice, eclipse).
2. Convert blockmap grids → metatile maps.
3. Run gbagfx / pret map build to produce layout.bin.
4. Point each pret map.json header at LAYOUT_*.
5. Rebuild ROM; verify warps from playable_layouts JSON.
