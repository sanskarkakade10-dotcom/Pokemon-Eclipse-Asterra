# Development Roadmap

## v6.7 — Build repair: working pret overlay + CI map-header validation

**Status: current**

- Replaced the no-op `sed` overlay (it edited `include/constants/region_map_sections.h`, which pret only generates during the build) with a data-first overlay that renames region-map section display names in `region_map_sections.json` and syncs the `region_map.c` dungeon symbols.
- Restored Route 1 / Route 2 / Verdant Forest wild encounter injection and the `include/asterra/` starter headers; the overlay is idempotent and fails loudly on missing pret files.
- CI map-header validation now understands the v2.3 schema (`maps` list + `starting_map`) and checks landmark maps, so the Build GBA job no longer fails before compiling.
- Trainer/gym party injection stays design-only until the injector is validated against an expanded base.

## v6.6 — Expanded remaining route events, island stubs, additional NPC trainers, map headers v2.3, overlay v6.6

**Status: previous**

- Expanded full story flow to v6.6 with additional route-specific competitive Nova race events, island stubs, and expanded named NPC trainer interactions with Gen 1-9 teams locked to official pixel map landmarks.
- Map headers refined to v2.3 with tighter visual notes from the provided official Asterra Region pixel map image.
- Overlay script bumped to v6.6 with refined identity notes.
- Continues overlay path for names/encounters; production track for geometry and expanded-dex remains.
- Original Eclipse Cycle, competitive non-supportive Nova, Gen 1-9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL preserved.

## v6.5 — Expanded route Nova races, additional NPC trainers, map headers v2.2, overlay v6.5

**Status: previous**

- Expanded full story flow to v6.5 with additional route-specific competitive Nova race events and expanded named NPC trainer interactions with Gen 1-9 teams locked to official pixel map landmarks.
- Map headers refined to v2.2 with tighter visual notes from the provided official Asterra Region pixel map image.
- Overlay script bumped to v6.5 with refined identity notes.
- Continues overlay path for names/encounters; production track for geometry and expanded-dex remains.
- Original Eclipse Cycle, competitive non-supportive Nova, Gen 1-9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL preserved.

## Post-v6.6 production track

1. Blockmap → tileset → layout.bin; point pret maps at Asterra LAYOUT_*
2. Adopt Gen 1–9 capable base; enable Mode B species
3. Produce original character OW/battle sprites from prompts (pokesprite + PokéAPI bulk for Pokémon only)
4. Story script.inc full Eclipse Cycle / Umbra / post-game pass from consolidated + island stubs
5. Eclipse Mega / Dynamax / Z engine hooks + Journey QoL (scaling, following, Arena) on expanded base

## Long-term goal

Playable Asterra ROM that is geographically, narratively, and mechanically distinct from FireRed end-to-end.
