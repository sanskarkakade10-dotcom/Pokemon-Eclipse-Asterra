# Pokémon Eclipse — Asterra

**Version 4.3 — Immersive trainers, progressive Nova, original sprites, level design**

Original FireRed-based ROM-hack project set in the **Asterra** region.

> This repository does **not** contain the original Pokémon FireRed ROM. CI builds against pret/pokefirered and applies Asterra overlays.

## Official map

The official Asterra Region pixel map is the geography source of truth. All locations (Aster Haven, Eclipse Haven, Frostpeak Mountains, Iceveil Town, Snowcrest Cave, Black Eclipse Zone, Crystalwood Forest, Celestia Highlands, Sunspire Desert, Azure Marshes, Duskwood, Tidefall Island, Mistral Isle, and the full route network) are documented in `docs/ASTERRA_REGION.md` and `data/maps/asterra_map_headers.json`. Blockmaps, playable layouts, and pret stubs exist for the early path and full region.

## What is different in the current data / ROM path

On the v4.0 branch:

1. **Location names** — full official map set.
2. **Route 1** — wild encounters mixed for Asterra flavor.
3. **Flavor text** — Aster Haven / Professor Lyra where patched.
4. **Full Gym path (1–8)** with progressive Gen 1–9 design teams and level curve.
5. **Expanded NPC trainers** across routes and cities with Gen 1–9 teams and original sprite IDs.
6. **Progressive Nova** teams from starter fight through Champion (strictly competitive).
7. **Original character sprite specs** for player, Nova, Lyra, all Gym Leaders, Elite Four, Team Umbra, and key NPCs.
8. **Level scaling philosophy** and Eclipse Intensity stub (Journey-inspired).

Map geometry in the built ROM is still Kanto-based until layout binaries are fully integrated; all design data is ready for that step.

## Sprites

- **Pokémon**: https://msikma.github.io/pokesprite/overview/dex-gen7.html and https://pokeapi.github.io/sprites/bulk.html only.
- **Characters / trainers**: Fully original designs only (see `data/characters/character_sprite_specs.json`). No FireRed reuse.

## Design pillars

- Completely original Asterra region and Eclipse Cycle story.
- Competitive rival **Nova** who never supports the player and gets progressively harder.
- Pokémon from Generations 1–9.
- Mega Evolution, Dynamax/Gigantamax, and Z-Moves as original Eclipse systems.
- Journey-inspired QoL (scaling, following Pokémon, open-world flexibility) without changing story or map identity.

## How to build

1. Open the Actions tab and run Build GBA on this branch.
2. Download the artifact.
3. Or locally: clone pret/pokefirered into `build/pokefirered`, run `./tools/apply_asterra_overlay.sh`, then `make`.

## Honest status

v2.6 introduced the first visible ROM changes. v4.3 locks immersive trainer, level, and sprite design on top of the full Gym path and official map data. Next: pret table injection, original sprite production, and full custom map layout binaries for a playable RC that no longer feels like Kanto.
