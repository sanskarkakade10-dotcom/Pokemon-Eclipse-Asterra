# Pokémon Eclipse — Asterra

**Version 4.4 — Full integration pass (trainers, sprites, maps, species)**

Original FireRed-based ROM-hack project set in the **Asterra** region.

> This repository does **not** contain the original Pokémon FireRed ROM. CI builds against pret/pokefirered and applies Asterra overlays.

## Official map

The official Asterra Region pixel map is the geography source of truth. Headers, blockmaps, playable layouts, and pret registration cover the full region. Early-path pret map.json stubs are complete; mid/late maps are registered for progressive layout binary integration.

## v4.4 integration package

| Step | Status in repo |
|------|----------------|
| Pret trainer/script injection | `tools/generate_pret_trainers.py` + `data/pret_injection/trainers/` |
| Original character sprites | Specs v2.0 + expanded prompt generator → `graphics/characters/prompts/` |
| Unique map layouts | Blockmaps + pret registration for all major cities/Gyms/League; early-path stubs ready |
| Gen 2–9 species expansion | `data/species/asterra_species_expansion.json` scaffold + sprite download flags |

## What the overlay changes today

1. Map section display names (Aster Haven, Eclipse Haven, … Black Eclipse Zone)
2. Route 1 / Route 2 / Verdant Forest wild tables
3. Aster Haven / Professor Lyra text
4. Rival fixed as **Nova**

Trainer parties, Nova progressive fights, and full custom geometry apply when injection outputs are linked into the pret tree at build time (see `docs/V4.4_FULL_INTEGRATION.md`).

## Sprites

- **Pokémon**: https://msikma.github.io/pokesprite/overview/dex-gen7.html and https://pokeapi.github.io/sprites/bulk.html only
- **Characters / trainers**: Original only — `data/characters/character_sprite_specs.json` + `tools/generate_character_sprite_prompts.py`

## Design pillars

- Original Asterra region and Eclipse Cycle story
- Competitive rival Nova (progressively harder; never supportive)
- Gen 1–9 ecosystem (Gen 1 playable now; expansion scaffolded)
- Mega / Dynamax / Z-Moves as Eclipse systems
- Journey-inspired QoL without changing story or map identity

## How to build

1. Actions → Build GBA on this branch, or
2. Clone pret/pokefirered into `build/pokefirered`, run `./tools/apply_asterra_overlay.sh`, run trainer generator, then `make`

## Docs

- `docs/V4.4_FULL_INTEGRATION.md` — how the four steps are applied
- `docs/TRAINER_AND_LEVEL_DESIGN.md` — level curve and trainer philosophy
- `docs/ASTERRA_REGION.md` — map geography
