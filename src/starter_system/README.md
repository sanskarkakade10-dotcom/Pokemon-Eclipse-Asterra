# Asterra Starter System (v0.2)

Data-driven multi-generation starter selection for Pokémon Eclipse — Asterra.

## Files

- `starter_sets.h` — Species tables for Gen I–III
- `rival_logic.h` — Counter-selection helper
- `starter_system.c` / `starter_selection.c` — Pure logic layer
- `menu_text.h` — Display strings for generation and starter menus
- `nova_trainers.h` / `nova_battle_contract.h` — Rival battle wiring contracts

## Integration

These headers and sources are copied into the pret/pokefirered tree by `tools/apply_asterra_overlay.sh` and then consumed by the script patches under `patches/v0.2/`.

The goal is a fully native FireRed script + engine implementation that still produces a standard `.gba`.
