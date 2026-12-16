# Changelog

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
