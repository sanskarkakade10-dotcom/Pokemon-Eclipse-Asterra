# Development Roadmap

## v0.1 — Foundation

**Status: complete**

- Repository created, story/characters/design documented.

## Map design (official pixel map)

**Status: complete (source of truth)**

- Full Asterra geography in `docs/ASTERRA_REGION.md` and `data/maps/asterra_map_headers.json`.

## v2.5 — Story / sprite pipeline polish

**Status: complete (docs)**

- Competitive rival, Gen 1–9 design notes, sprite sources documented.

## v2.6 — Real pret integration (PLAYABLE DIFFERENCE)

**Status: complete**

First branch that changes the **built GBA ROM**:

- Map names: Aster Haven, Eclipse Haven, Verdant Forest, Black Eclipse Zone, etc.
- Route 1 wild encounters: Oddish, Bellsprout, Nidoran, Spearow mixed with Pidgey/Rattata.
- Opening text: Aster Haven / Professor Lyra where text.inc is patched.
- CI verifies overlay before build and uploads a non-vanilla ROM.

## v2.7 — Full map name adaptation

**Status: complete**

- Expanded overlay renames for Snowcrest Cave, Glacier Pass, Iceveil, Frostpeak, Routes 2–19, islands, etc.

## v2.8 — Connections, events, blockmap stubs

**Status: current**

- Connection validator
- Event placements for all maps (story hooks on Aster Haven, Route 1, Eclipse Haven, Celestia, Black Eclipse Zone, etc.)
- Sample blockmap generator aligned to official map headers

## Next (v2.9+)

- Rival string renames to Nova (competitive dialogue).
- More route encounter tables across early game.
- Starter gift / lab script wiring using asterra headers.
- Begin unique map layouts (not only name overlays on Kanto geometry).
- Species expansion path for Gen 2–9 (long-term).

## Long-term goal

Original Asterra story and region, multi-gen ecosystem, advanced battle systems, polished playable ROM distinct from FireRed.
