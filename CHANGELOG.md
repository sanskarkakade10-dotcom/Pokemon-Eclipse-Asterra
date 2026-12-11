# Changelog

## v3.0 — Character sprites & Eclipse mechanics scaffolding

- Added original character sprite specification JSON (`data/characters/character_sprite_specs.json`) covering protagonist options, Nova, Professor Lyra, Gym Leaders, Elite Four, and Team Umbra ranks. All designs are original and distinct from FireRed/LeafGreen.
- Added `tools/generate_character_sprite_stubs.py` to emit placeholder directories and style notes for artists / generation tools.
- Expanded `docs/SPRITES_AND_ASSETS.md` with concrete character checklist and pokesprite / PokéAPI bulk workflow.
- New `docs/ECLIPSE_MECHANICS.md` describing how Mega Evolution, Dynamax/Gigantamax, and Z-Moves are expressed as Asterra Eclipse Cycle systems rather than direct ports.
- Confirmed official Asterra Region pixel map remains the sole geography source of truth (see docs/ASTERRA_REGION.md and data/maps/asterra_map_headers.json).
- Updated roadmap and sprite documentation.

## v2.9 — Zone wild encounters

- Added `data/encounters/asterra_zone_encounters.json` with full ecological-zone tables tied to the official Asterra pixel map.
- Zones: central spine, western forests, northwest coast, southern desert, southern lowlands, eastern wetlands, northern mountains, Black Eclipse, islands.
- Species themed by zone; Gen 1–9 design coverage (Gen 4+ flagged for species expansion).
- Added `tools/generate_zone_encounters.py` to expand zones into per-map JSON + pret stubs.
- Updated encounters README.

## v2.8 — Map connections, events, blockmap stubs

- Added `tools/validate_map_connections.py` (bidirectional connection checks).
- Added `tools/generate_event_placements.py` (NPCs, trainers, warps, story hooks for all maps; key story locations fully specified).
- Updated `tools/generate_map_blockmaps.py` for current dict-schema headers and richer type defaults.
- Documented map data pipeline in `data/maps/README.md`.
- Continues toward custom layouts while keeping the official pixel map as geography source of truth.

## v2.7 — Full Asterra map adaptation

- Overlay expanded to rename many more map sections to match the official Asterra Region pixel map (Snowcrest Cave, Glacier Pass, Iceveil Town, Frostpeak Mountains, Desert Ruins, Crystalwood Forest, Routes 2–19, Mistral Isle, etc.).
- Official pixel map remains the geography source of truth (see docs/ASTERRA_REGION.md and data/maps/asterra_map_headers.json).
- Added sprite download pipeline stub (`tools/download_pokemon_sprites.py`) pointing to pokesprite and PokéAPI bulk sources.
- Character sprites continue to require original designs.

## v2.6 — Real pret integration (visible ROM changes)

- **Map names** now change in-game (Aster Haven, Eclipse Haven, Verdant Forest, Seabreeze City, Harbor City, Twilight Town, Stormpeak City, Celestia Highlands, Mirage Town, Aurora City, Tidefall Island, Black Eclipse Zone).
- **Route 1 encounters** no longer pure Pidgey/Rattata: Oddish, Bellsprout, Nidoran♀/♂, Spearow added.
- Opening area text patches: Aster Haven / Professor Lyra.
- Overlay script actually edits pret JSON/source before `make`.
- CI verifies ASTER HAVEN and SPECIES_ODDISH are present in the pret tree before building.

## v2.5 — Map confirmation, competitive rival, sprite pipeline

- Official pixel map confirmed in headers/docs.
- Nova documented as competitive and non-supportive.
- Gen 1–9, Mega, Dynamax, Z-Moves design notes; sprite sources documented.

## Earlier

- Foundation docs, map headers, generators, scaffolding branches (v0.1–v2.4).
- Note: scaffolding alone did not change the playable ROM; v2.6 is the first integration that does.
