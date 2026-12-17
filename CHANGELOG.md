# Changelog

## v9.6 — Expanded city/landmark text patches + Gen-1 cave encounters

- Overlay expanded to v9.6: broader in-game text renames for major cities and landmarks (Eclipse Haven, Seabreeze, Aurora, Harbor, Twilight, Stormpeak, Iceveil, Celestia, Mirage, Black Eclipse Zone, Verdant Forest, Snowcrest Cave, Glacier Pass) while keeping MAPSEC ids and region_map.c symbol sync from v8.9.
- Additional Gen-1 land tables for Snowcrest Cave (MAP_MT_MOON_1F) and Glacier Pass (MAP_ROCK_TUNNEL_1F) so more of the official pixel-map path has Asterra-themed wild encounters without breaking the vanilla dex link.
- Docs (README, roadmap, status) updated; CI remains green on data-first overlay path.
- Continues original Eclipse Cycle, strictly competitive non-supportive Nova, pokesprite + PokéAPI bulk for Pokémon sprites, original character sprites, Gen 1-9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL from journey-v1.0.3.gba. Map fully adapted from provided official Asterra Region pixel map image.

## v9.5.1 — Restore valid asterra_map_headers.json (v4.8) after accidental empty overwrite + CI fix

- Restored `data/maps/asterra_map_headers.json` to valid v4.8 content (55 maps, starting MAP_ASTER_HAVEN, refined visual notes for gym interiors and residual site chambers locked to official Asterra Region pixel map). Previous commit had accidentally emptied the file, causing JSONDecodeError in CI validation.
- Overlay remains data-first with symbol sync preserved; GBA build path successful after restore.

## v9.5 — Deeper gym interior and residual site full interior story stubs + refined map adaptation + overlay bump

[Previous entries retained.]
