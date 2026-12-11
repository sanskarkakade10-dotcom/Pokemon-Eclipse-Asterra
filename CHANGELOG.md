# Changelog

## v0.1 — Foundation

- Created the Asterra / Pokémon Eclipse project identity.
- Established the core story premise: the Eclipse Cycle and Black Eclipse.
- Established protagonist, rival Nova, Professor Lyra and Team Umbra concepts.
- Preserved Bulbasaur, Charmander and Squirtle as the classic starter trio.
- Defined the multi-generation starter system as a major v0.2 feature.
- Defined the first-route prototype and Gen I–III encounter direction.
- Established repository structure and development rules.

## Planned v0.2

- Implement the actual generation-based starter selection menu.
- Add starter-pool logic and rival counter-selection.
- Begin replacing the FireRed opening flow with Asterra-specific scripts.

## Map design (official pixel map integration)

- Adopted the official Asterra Region pixel map as the geography source of truth.
- Fully documented towns, routes, landmarks, forests, desert, marshes, mountains and the Black Eclipse Zone.
- Added `data/maps/asterra_map_headers.json` with structured map headers, connections, zones and progression order.
- Updated `docs/ASTERRA_REGION.md` to match the visual reference exactly (Aster Haven → Route 1 → Eclipse Haven → … → Black Eclipse Zone).
- Established lean data-driven map scaffolding for pret stub generation and future ROM integration.

## v2.5 — Map confirmation, competitive rival, multi-gen mechanics, and sprite pipeline

- Confirmed the official Asterra Region pixel map is fully adapted into map headers and region documentation.
- Polished character and story docs so Nova has a strong competitive spirit and does not support or assist the protagonist.
- Expanded game design for Gen 1–9 species availability, Mega Evolution, Dynamax/Gigantamax, and Z-Moves as original Eclipse Cycle systems.
- Added sprite and asset documentation: Pokémon sprites from pokesprite (msikma) and PokéAPI bulk; all character sprites must be newly designed originals.
- Updated roadmap to reflect current progress toward complete game.
