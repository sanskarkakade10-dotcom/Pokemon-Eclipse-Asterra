# Changelog

## v3.1 — Fixed rival name: Nova

- Rival is always **Nova**. Intro no longer treats the rival as a player-named character (Blue/Gary defaults replaced).
- Overlay patches default rival names and "What is your rival's name?" style prompts to Nova.
- Added `docs/NOVA_RIVAL.md`.

## v3.0 — Character sprites & Eclipse mechanics scaffolding

- Added original character sprite specification JSON (`data/characters/character_sprite_specs.json`).
- Added `tools/generate_character_sprite_stubs.py`.
- Expanded `docs/SPRITES_AND_ASSETS.md`.
- New `docs/ECLIPSE_MECHANICS.md` (Mega / Dynamax / Z as Eclipse systems).
- Confirmed official Asterra Region pixel map as geography source of truth.

## v2.9 — Zone wild encounters

- Ecological-zone encounter tables tied to the official Asterra pixel map.
- `tools/generate_zone_encounters.py`.

## v2.8 — Map connections, events, blockmap stubs

- Connection validator, event placements, blockmap generator.

## v2.7 — Full Asterra map adaptation

- Expanded overlay renames for full official pixel map.
- Sprite pipeline stub (pokesprite + PokéAPI bulk).

## v2.6 — Real pret integration (visible ROM changes)

- Map names, Route 1 encounters, Aster Haven / Professor Lyra text.

## Earlier

- Foundation through v2.5 (story, competitive Nova design, map headers).
