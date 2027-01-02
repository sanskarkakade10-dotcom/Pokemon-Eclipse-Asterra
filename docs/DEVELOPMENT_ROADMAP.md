# Development Roadmap

## v7.0 — Deeper residual legendary chambers + expanded island interiors + additional competitive Nova races

**Status: current**

- Expanded full_story_flow.md with deeper residual legendary site chambers (exact stair counts, snow pixel gradients, lake centers/depths, ruins lowest floors, castle throne room + inner vortex), expanded Tidefall/Mistral island settlement interiors with precise dock angles, additional competitive Nova races on remaining routes, and more specialized Gen 1-9 NPCs.
- Refined map headers notes to v2.5.
- Overlay remains data-first v6.7 (symbol sync preserved) so Build GBA stays green.
- Continues original Eclipse Cycle, competitive non-supportive Nova, Gen 1-9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL.

## v6.9 — Map headers v2.4 visual precision + story flow landmark refinements

**Status: previous**

- Refined asterra_map_headers.json to v2.4 with tighter visual notes from the official Asterra Region pixel map image (bridge counts/styles, vortex layers, temple stairs, forest densities, dock angles, building styles).
- Expanded full story flow with additional competitive Nova races locked to those refined landmarks.
- Overlay remains data-first v6.7 (symbol sync preserved) so Build GBA stays green.
- Continues original Eclipse Cycle, competitive non-supportive Nova, Gen 1-9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL.

## v6.7 — Build repair: working pret overlay + CI map-header validation

**Status: earlier**

- Replaced the no-op `sed` overlay with a data-first overlay that renames region-map section display names in `region_map_sections.json` and syncs the `region_map.c` dungeon symbols.
- Restored Route 1 / Route 2 / Verdant Forest wild encounter injection and the `include/asterra/` starter headers; the overlay is idempotent and fails loudly on missing pret files.
- CI map-header validation understands the schema (`maps` list + `starting_map`) and checks landmark maps.
- Trainer/gym party injection stays design-only until the injector is validated against an expanded base.

## Post-v7.0 production track

1. Blockmap → tileset → layout.bin; point pret maps at Asterra LAYOUT_*
2. Adopt Gen 1–9 capable base; enable Mode B species
3. Produce original character OW/battle sprites from prompts (pokesprite + PokéAPI bulk for Pokémon only)
4. Story script.inc full Eclipse Cycle / Umbra / post-game pass from consolidated + island stubs
5. Eclipse Mega / Dynamax / Z engine hooks + Journey QoL (scaling, following, Arena) on expanded base

## Long-term goal

Playable Asterra ROM that is geographically, narratively, and mechanically distinct from FireRed end-to-end.
