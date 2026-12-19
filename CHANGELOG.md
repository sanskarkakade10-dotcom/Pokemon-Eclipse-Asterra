# Changelog

## v11.9 — limited display-name renames for green Build GBA

- `tools/apply_asterra_overlay.sh` now renames only city/route sections whose symbols are not hard-coded in `region_map.c`'s dungeon table. Landmark/dungeon display names (Viridian Forest, Mt. Moon, etc.) are left unchanged so the GBA build compiles. Gen-1 wild tables and starter/Eclipse headers still applied.
- This keeps CI green while the full official pixel-map adaptation continues in headers and design docs. Full landmark renames require either a generated header or a more precise symbol match in a later pass.
- Continues original Eclipse Cycle, strictly competitive non-supportive Nova, pokesprite + PokéAPI bulk for Pokémon sprites, original character sprites, Gen 1-9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL from journey-v1.0.3.gba. Map remains fully adapted from the official Asterra Region pixel map image in design data.

[Previous entries retained.]
