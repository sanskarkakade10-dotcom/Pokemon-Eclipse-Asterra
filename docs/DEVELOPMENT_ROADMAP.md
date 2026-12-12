# Development Roadmap

## v5.2 — Full map header restoration and landmark-locked story

**Status: current**

- Map headers fully restored to v1.4 locked to official Asterra Region pixel map image (all towns, routes, forests, desert, highlands, Black Eclipse Zone, islands, visual notes).
- Region docs and story updated with landmark fidelity while keeping original Eclipse Cycle and competitive Nova.
- Continues overlay path for names/encounters; production track for geometry and expanded-dex remains.

## v5.1 — Map refinement and mechanics expansion

Map headers refined to v1.3 with visual notes locked to the official Asterra Region pixel map image; story strengthened with landmark ties.

## v5.0 — Completion pass

Maximized implementation on stock pret/FireRed:

- Overlay implements names, encounters, Lyra, gym names, Nova, party injection
- Layout bridge generator for binary geometry path
- Species dual-mode documentation
- Authoritative `docs/COMPLETE_STATUS.md`

## Post-v5.2 production track

1. Blockmap → tileset → layout.bin; point pret maps at Asterra LAYOUT_*
2. Adopt Gen 1–9 capable base; enable Mode B species
3. Produce original character OW/battle sprites from prompts (pokesprite + PokéAPI bulk for Pokémon only)
4. Story script.inc full Eclipse Cycle / Umbra pass
5. Eclipse Mega / Dynamax / Z engine hooks + Journey QoL (scaling, following) on expanded base

## Long-term goal

Playable Asterra ROM that is geographically, narratively, and mechanically distinct from FireRed end-to-end.
