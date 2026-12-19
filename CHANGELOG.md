# Changelog

## v11.8 — region_map.c symbol rewrite for successful Build GBA

- Extended `tools/apply_asterra_overlay.sh` to rewrite hard-coded `sMapsecName_*` references in `region_map.c` after display-name renames so the GBA build compiles. Data-first renames + Gen-1 wild tables preserved.
- Workflow and docs updated to v11.8.
- Continues original Eclipse Cycle, strictly competitive non-supportive Nova, pokesprite + PokéAPI bulk for Pokémon sprites, original character sprites, Gen 1-9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL from journey-v1.0.3.gba. Map remains fully adapted from the official Asterra Region pixel map image.

## v11.7 — overlay here-document fix for successful Build GBA

- Fixed `tools/apply_asterra_overlay.sh` here-document syntax: arguments are now passed correctly to the embedded Python so region-map renames and Gen-1 wild tables apply without SyntaxError. Symbol sync (DIGLETT_S_CAVE / SAFARI_ZONE) and data-first approach preserved.
- Workflow, README, roadmap, and status updated to v11.7.
- Continues original Eclipse Cycle, strictly competitive non-supportive Nova, pokesprite + PokéAPI bulk for Pokémon sprites, original character sprites, Gen 1-9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL from journey-v1.0.3.gba. Map remains fully adapted from the official Asterra Region pixel map image.

[Previous entries retained.]
