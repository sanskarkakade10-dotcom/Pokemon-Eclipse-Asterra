# Pokémon Eclipse — Asterra

**Version 4.2 — Full Gym path and Elite Four scaffolding**

Original FireRed-based ROM-hack project set in the **Asterra** region.

> This repository does **not** contain the original Pokémon FireRed ROM. CI builds against pret/pokefirered and applies Asterra overlays.

## Official map

The official Asterra Region pixel map is the geography source of truth. All locations (Aster Haven, Eclipse Haven, Frostpeak Mountains, Iceveil Town, Snowcrest Cave, Black Eclipse Zone, Crystalwood Forest, Celestia Highlands, Sunspire Desert, Azure Marshes, Duskwood, Tidefall Island, Mistral Isle, and the full route network) are documented in `docs/ASTERRA_REGION.md` and `data/maps/asterra_map_headers.json`. Blockmaps, playable layouts, and pret stubs exist for the early path and full region draft.

## What is different in the current ROM build

On the v4.0 branch (or after merge):

1. **Location names** — expanded set matching the official map (including Snowcrest Cave, Glacier Pass, Iceveil Town, Frostpeak Mountains, Routes 2–19, etc.).
2. **Route 1** — wild Pokémon include Oddish, Bellsprout, Nidoran, Spearow.
3. **Flavor text** — Aster Haven / Professor Lyra in opening-area text where patched.
4. **Data layer** — Full gym scripts through eighth Gym, Elite Four stubs, NPC trainers, scaling stubs, and map headers fully adapted from the pixel map.

Map geometry remains based on Kanto layouts for now in the built ROM; full custom blockmaps and pret map registration are prepared for the next integration phase.

## Sprites

- **Pokémon**: Use https://msikma.github.io/pokesprite/overview/dex-gen7.html and https://pokeapi.github.io/sprites/bulk.html
- **Characters** (player, Nova, Lyra, Gym Leaders, Team Umbra, NPCs): original designs only. Do not reuse FireRed sprites.

See `docs/SPRITES_AND_ASSETS.md` and `tools/download_pokemon_sprites.py`.

## Design pillars

- Completely original Asterra region and Eclipse Cycle story (not a Kanto retelling).
- Competitive rival **Nova** who does not support the player.
- Pokémon from Generations 1–9.
- Mega Evolution, Dynamax/Gigantamax, and Z-Moves as original Eclipse systems.
- Mechanisms adapted from Journey ROM hack (scaling, following Pokémon, open-world QoL) while preserving original story and map.

## How to build

1. Open the Actions tab and run Build GBA on this branch.
2. Download the artifact.
3. Or locally: clone pret/pokefirered into `build/pokefirered`, run `./tools/apply_asterra_overlay.sh`, then `make`.

## Honest status

v2.6 introduced the first visible ROM changes. Subsequent versions expand data, scripts, and map adaptation to the full official pixel map. Current focus: concrete full Gym progression (1–8), Elite Four scaffolding, NPC teams, and mechanics stubs toward a playable RC covering Aster Haven through Black Eclipse approaches and League.
