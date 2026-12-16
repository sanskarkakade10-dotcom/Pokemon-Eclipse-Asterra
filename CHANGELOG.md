# Changelog

## v8.9 — Fix region_map.c symbol sync so the GBA build succeeds

- Overlay v8.9: corrected the two hard-coded `region_map.c` symbol replacements that v8.8 missed. Pret generates `sMapsecName_DIGLETT_S_CAVE` (from "DIGLETT'S CAVE") and `sMapsecName_SAFARI_ZONE` (from "SAFARI ZONE"). Previous sync looked for the wrong identifiers, leaving dangling references after the display-name renames and failing `make` at `region_map.o`.
- Stale-symbol assertion updated to the real identifiers. Overlay remains data-first and idempotent against current pret/pokefirered. No Gen 2+ species injected.
- Continues original Eclipse Cycle story, strictly competitive non-supportive Nova, Pokémon sprites from pokesprite + PokéAPI bulk, original character sprites, Gen 1-9, Eclipse Mega/Dynamax/Z as Resonance/Amplification/Catalysts, Journey-inspired QoL. Map remains fully adapted from the provided official Asterra Region pixel map image.

## v8.8 — Expand Asterra map adaptation in compiling overlay + more Gen-1 encounters

- Overlay v8.8: expanded region-map display-name renames locked to the official Asterra Region pixel map image (Aster Haven, Eclipse Haven, Seabreeze City, Aurora City, Harbor City, Twilight Town, Stormpeak City, Iceveil Town, Celestia Highlands, Mirage Town, Black Eclipse Zone, Verdant Forest, Snowcrest Cave, Glacier Pass, Tidefall Island, Desert Ruins, Duskwood, Azure Marshes, Crystalwood Forest, Emerald Grove, Frostpeak Mountains). Idempotent, data-first, no Gen 2+ injection.
- Added Gen-1 land encounter tables for Route 3, Route 4, Route 11, and Route 22 (Oddish/Bellsprout/Nidoran/Spearow/Pidgey/Rattata/Sandshrew/Ekans/Mankey mix matching early Asterra zones).
- Map headers refined to v4.3 with tighter visual notes from the provided official pixel map (bridge styles and counts on the central river, Celestia temple multi-level stairs, purple vortex layers and castle scale, lake shapes and boardwalk densities, dock angles and island settlements, building roof color clusters, snow density gradients on Frostpeak).
- Continues original Eclipse Cycle story, strictly competitive non-supportive Nova, Pokémon sprites from pokesprite + PokéAPI bulk, original character sprites, Gen 1-9, Eclipse Mega/Dynamax/Z as Resonance/Amplification/Catalysts, Journey-inspired QoL.

## v8.7 — Restore a compiling overlay and lock the official Asterra map

Builds on this branch were failing before `make`: `asterra_map_headers.json` had been reduced to a version note (no `starting_map`), and `tools/apply_asterra_overlay.sh` only printed a line. v8.7 puts both back.

- Map headers v4.2: 55 maps from the official pixel map, `starting_map` `MAP_ASTER_HAVEN`, connections for the river, forests, desert, islands, Frostpeak, and Black Eclipse Zone.
- Overlay v8.7 again renames region-map display names, syncs `region_map.c` symbols, writes Route 1 / Route 2 / Verdant Forest encounters, and installs starter plus Eclipse headers. Idempotent against current pret/pokefirered. Does not inject Gen 2+ species into the vanilla linker.
- Gym, Elite Four, Champion Nova, and six new NPC teams now actually contain mixed Gen 1–9 Pokémon. Nova's Route 1 script refuses help.
- Sprites downloaded from pokesprite and PokéAPI. Original character sheets added for the player, Nova, Lyra, and four gym leaders.

## v8.6 — Story and map notes

Southern desert and Emerald Grove story notes, overlay stubbed to v8.6 (did not compile).

## Earlier

See previous entries.
