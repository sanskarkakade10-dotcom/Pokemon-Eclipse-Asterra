# Development Roadmap

## v8.9 — Fix region_map symbol sync so the GBA build succeeds

**Status: current**

- Overlay v8.9: corrected `region_map.c` symbol replacements for the actual pret-generated identifiers `sMapsecName_DIGLETT_S_CAVE` (Crystalwood Forest) and `sMapsecName_SAFARI_ZONE` (Emerald Grove). Previous v8.8 looked for non-existent symbols, so `make` failed at `region_map.o`.
- Stale-symbol assertion updated to match. Overlay remains data-first, idempotent, Gen-1 encounters only, full official Asterra pixel-map display names.
- Map headers stay at v4.3 locked to the provided Asterra Region pixel map image.
- Continues original Eclipse Cycle story, strictly competitive non-supportive Nova, Pokémon sprites from pokesprite + PokéAPI bulk, original character sprites, Gen 1–9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL.

## v8.8 — Expand Asterra map adaptation in compiling overlay + more Gen-1 encounters

**Status: previous**

## Post-v8.9 production track

1. Blockmap → tileset → layout.bin; point pret maps at Asterra LAYOUT_*
2. Adopt Gen 1–9 capable base; enable Mode B species
3. Produce original character OW/battle sprites from prompts (pokesprite + PokéAPI bulk for Pokémon only)
4. Story script.inc full Eclipse Cycle / Umbra / post-game pass from consolidated stubs
5. Eclipse Mega / Dynamax / Z engine hooks + Journey QoL (scaling, following, Arena) on expanded base

## Long-term goal

Playable Asterra ROM that is geographically, narratively, and mechanically distinct from FireRed end-to-end.
