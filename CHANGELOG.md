# Changelog

## v11.7 — overlay here-document fix for successful Build GBA

- Fixed `tools/apply_asterra_overlay.sh` here-document syntax: arguments are now passed correctly to the embedded Python so region-map renames and Gen-1 wild tables apply without SyntaxError. Symbol sync (DIGLETT_S_CAVE / SAFARI_ZONE) and data-first approach preserved.
- Workflow, README, roadmap, and status updated to v11.7.
- Continues original Eclipse Cycle, strictly competitive non-supportive Nova, pokesprite + PokéAPI bulk for Pokémon sprites, original character sprites, Gen 1-9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL from journey-v1.0.3.gba. Map remains fully adapted from the official Asterra Region pixel map image.

## v11.6 — residual site and coastal refinements, map notes to v6.4, overlay v11.6

- Expanded `data/scripts/full_story_flow.md` to v11.6 with further refined residual legendary site chambers (Celestia temple inner tiers with exact stair counts and multi-level approaches, Frostpeak multi-peak summits with snow pixel gradients and distinct shapes, Duskwood lake center, Crystalwood lake depths, Desert Ruins lowest levels, Black Eclipse castle throne room + inner vortex layers) and expanded Tidefall/Mistral island settlement interiors with precise dock angles; more specialized Gen 1-9 NPCs on residual sites, islands, and remaining route edges; refined residual legendary interruptions with competitive Nova; added Emerald Grove full pond network and Route 19 coastal path competitive Nova races.
- Map headers note refined to v6.4 for tighter visual precision from the provided official Asterra Region pixel map image.
- Docs updated; overlay remains data-first with symbol sync preserved so GBA CI stays green.

## v11.5 — restored full data-first overlay (Gen-1 encounters + symbol sync), residual refinements

- Restored complete `tools/apply_asterra_overlay.sh` that renames region-map display names (Aster Haven through Black Eclipse Zone and landmarks) in `region_map_sections.json`, injects Gen-1 land tables for Route 1 / Route 2 / Verdant Forest, installs starter and Eclipse headers, and preserves the v8.9 symbol sync so `region_map.c` compiles.
- Docs (README, roadmap, status) updated to v11.5. Map remains fully adapted from the official Asterra Region pixel map image.
- Continues original Eclipse Cycle, strictly competitive non-supportive Nova, pokesprite + PokéAPI bulk for Pokémon sprites, original character sprites, Gen 1-9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL from journey-v1.0.3.gba.

[Previous entries retained.]
