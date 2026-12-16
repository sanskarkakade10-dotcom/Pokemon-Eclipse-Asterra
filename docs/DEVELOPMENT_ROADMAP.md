# Development Roadmap

## v8.7 — Restore a compiling overlay and lock the official Asterra map

**Status: current**

- Overlay v8.7 again renames region-map display names (Aster Haven through Black Eclipse Zone and key landmarks), syncs `region_map.c` symbols, writes Route 1 / Route 2 / Verdant Forest Gen-1 land encounters, and installs starter + Eclipse headers. Idempotent against current pret/pokefirered. Does not inject Gen 2+ species into the vanilla linker (that is what previously broke builds).
- Map headers v4.2: 55 maps from the official pixel map, `starting_map` `MAP_ASTER_HAVEN`, connections for the river, forests, desert, islands, Frostpeak, and Black Eclipse Zone. Validation now matches the real schema.
- Gym, Elite Four, Champion Nova, and NPC teams contain mixed Gen 1–9 Pokémon. Nova remains strictly competitive and non-supportive.
- Pokémon sprites from pokesprite + PokéAPI bulk; original character sheets for player, Nova, Lyra, and gym leaders.
- Continues original Eclipse Cycle story, Gen 1–9 content, Eclipse Mega/Dynamax/Z as Resonance/Amplification/Catalysts, and Journey-inspired QoL.

## v8.6 — Expanded full story flow with refined pret-style competitive Nova races on southern desert/central landmarks

**Status: previous**

## Post-v8.7 production track

1. Blockmap → tileset → layout.bin; point pret maps at Asterra LAYOUT_*
2. Adopt Gen 1–9 capable base; enable Mode B species
3. Produce original character OW/battle sprites from prompts (pokesprite + PokéAPI bulk for Pokémon only)
4. Story script.inc full Eclipse Cycle / Umbra / post-game pass from consolidated stubs
5. Eclipse Mega / Dynamax / Z engine hooks + Journey QoL (scaling, following, Arena) on expanded base

## Long-term goal

Playable Asterra ROM that is geographically, narratively, and mechanically distinct from FireRed end-to-end.
