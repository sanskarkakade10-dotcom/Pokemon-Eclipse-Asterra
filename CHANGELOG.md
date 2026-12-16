# Changelog

## v9.1 — Expanded original story stubs for remaining landmarks

- Expanded `data/scripts/full_story_flow.md` to v9.1 with additional detailed pret-style competitive Nova race events on remaining routes and landmarks locked to the official Asterra Region pixel map image (Route 19 full coastal approaches, Emerald Grove pond network refinements, Desert Ruins multi-level interiors and dune approaches, Black Eclipse outer vortex field transitions, post-game residual expansions with competitive Nova interruptions, island settlement interiors, and more specialized Gen 1-9 NPCs).
- Overlay version bumped to v9.1 (logic and region_map.c symbol sync unchanged from v8.9/v9.0; data-first, idempotent, Gen-1 encounters only, full official pixel-map display names). GBA build remains successful.
- Updated README, DEVELOPMENT_ROADMAP, COMPLETE_STATUS.
- Continues original Eclipse Cycle story, strictly competitive non-supportive Nova, Pokémon sprites from pokesprite + PokéAPI bulk, original character sprites, Gen 1-9, Eclipse Mega/Dynamax/Z as Resonance/Amplification/Catalysts, Journey-inspired QoL from journey-v1.0.3.gba. Map remains fully adapted from the provided official Asterra Region pixel map image.

## v9.0 — Refined official Asterra map notes + expanded original story stubs

- Map headers refined to v4.4 with tighter visual notes from the provided official Asterra Region pixel map image (exact central river bridge counts and styles, Celestia temple multi-level stair detail and tree density, purple vortex particle layers and castle tower scale, Crystalwood/Verdant/Duskwood lake shapes and boardwalk densities, island dock angles and settlement building counts, Frostpeak snow density gradients and peak shapes, Harbor/Seabreeze/Twilight lighthouse placements and roof color clusters).
- Expanded `data/scripts/full_story_flow.md` to v9.0 with additional detailed pret-style competitive Nova race events on remaining landmarks (Route 19 full coastal, Emerald Grove ponds, Desert Ruins interiors, Black Eclipse outer vortex, post-game residual expansions) and more specialized Gen 1-9 NPCs.
- Overlay version bumped to v9.0 (logic unchanged from v8.9; data-first, idempotent, Gen-1 encounters only, full official pixel-map display names). region_map.c symbol sync preserved so GBA build succeeds.
- Updated README, DEVELOPMENT_ROADMAP, COMPLETE_STATUS.
- Continues original Eclipse Cycle story, strictly competitive non-supportive Nova, Pokémon sprites from pokesprite + PokéAPI bulk, original character sprites, Gen 1-9, Eclipse Mega/Dynamax/Z as Resonance/Amplification/Catalysts, Journey-inspired QoL from journey-v1.0.3.gba. Map remains fully adapted from the provided official Asterra Region pixel map image.

## v8.9 — Fix region_map.c symbol sync so the GBA build succeeds

- Overlay v8.9: corrected the two hard-coded `region_map.c` symbol replacements that v8.8 missed. Pret generates `sMapsecName_DIGLETT_S_CAVE` (from "DIGLETT'S CAVE") and `sMapsecName_SAFARI_ZONE` (from "SAFARI ZONE"). Previous sync looked for the wrong identifiers, leaving dangling references after the display-name renames and failing `make` at `region_map.o`.
- Stale-symbol assertion updated to the real identifiers. Overlay remains data-first and idempotent against current pret/pokefirered. No Gen 2+ species injected.
- Continues original Eclipse Cycle story, strictly competitive non-supportive Nova, Pokémon sprites from pokesprite + PokéAPI bulk, original character sprites, Gen 1-9, Eclipse Mega/Dynamax/Z as Resonance/Amplification/Catalysts, Journey-inspired QoL. Map remains fully adapted from the provided official Asterra Region pixel map image.

## Earlier

See previous entries.
