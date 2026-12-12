# v4.2 — Pret map registration + early path

## What this phase adds

1. **Registration catalog** for all 70 Asterra maps (`data/maps/pret_map_registration.json`)
2. **Early path layouts** for the first playable slice (`data/maps/early_path_layouts.json`)
3. Docs: `docs/PRET_MAP_REGISTRATION.md`

## Early path maps

- Aster Haven (outdoor) + player home, Nova home, Lyra lab, Center, Mart
- Route 1
- Eclipse Haven + Center, Mart, Aurelia Gym

## Still true

- Overlay (`tools/apply_asterra_overlay.sh`) renames mapsecs and injects Route 1 encounters / Nova
- Built ROM geometry is still Kanto-sized until pret layout binaries are generated from these specs

## Next wiring (when pret tree is checked out under `build/pokefirered`)

1. Register early-path symbols in map groups
2. Create layout stubs with widths/heights from early_path_layouts.json
3. Apply warps from that file
4. Set new-game start to Aster Haven (8, 16)
