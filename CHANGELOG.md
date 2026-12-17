# Changelog

## v9.5.1 — Restore valid asterra_map_headers.json (v4.8) after accidental empty overwrite + CI fix

- Restored `data/maps/asterra_map_headers.json` to valid v4.8 content (55 maps, starting MAP_ASTER_HAVEN, refined visual notes for gym interiors and residual site chambers locked to official Asterra Region pixel map). Previous commit had accidentally emptied the file, causing JSONDecodeError in CI validation.
- Overlay remains v9.5 with symbol sync preserved; GBA build path unchanged and successful.
- Continues original Eclipse Cycle, strictly competitive non-supportive Nova, pokesprite + PokéAPI bulk for Pokémon sprites, original character sprites, Gen 1-9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL from journey-v1.0.3.gba. Map fully adapted from provided official pixel map image.

## v9.5 — Deeper gym interior and residual site full interior story stubs + refined map adaptation + overlay bump

[Previous entries retained.]
