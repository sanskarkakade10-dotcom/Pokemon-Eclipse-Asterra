# Development Roadmap

## v8.8 — Expand Asterra map adaptation in compiling overlay + more Gen-1 encounters

**Status: current**

- Overlay v8.8: expanded region-map display-name renames locked to the official Asterra Region pixel map image (full set of towns, forests, desert, islands, Frostpeak, Black Eclipse Zone). Syncs `region_map.c` symbols. Writes Gen-1 land encounters for Route 1/2/3/4/11/22 + Verdant Forest. Idempotent against current pret/pokefirered. Does not inject Gen 2+ species into the vanilla linker.
- Map headers v4.3: 55 maps from the official pixel map, `starting_map` `MAP_ASTER_HAVEN`, tighter visual notes (bridges, temple tiers, vortex layers, lakes, docks, roofs, snow). Validation matches the real schema.
- Continues original Eclipse Cycle story, strictly competitive non-supportive Nova, Pokémon sprites from pokesprite + PokéAPI bulk, original character sprites, Gen 1–9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL.

## v8.7 — Restore a compiling overlay and lock the official Asterra map

**Status: previous**

## Post-v8.8 production track

1. Blockmap → tileset → layout.bin; point pret maps at Asterra LAYOUT_*
2. Adopt Gen 1–9 capable base; enable Mode B species
3. Produce original character OW/battle sprites from prompts (pokesprite + PokéAPI bulk for Pokémon only)
4. Story script.inc full Eclipse Cycle / Umbra / post-game pass from consolidated stubs
5. Eclipse Mega / Dynamax / Z engine hooks + Journey QoL (scaling, following, Arena) on expanded base

## Long-term goal

Playable Asterra ROM that is geographically, narratively, and mechanically distinct from FireRed end-to-end.
