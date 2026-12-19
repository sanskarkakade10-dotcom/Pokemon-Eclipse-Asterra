# Pokémon Eclipse — Asterra

**Version 11.8 — region_map.c dungeon symbol sync fixed so Build GBA compiles after display-name renames; map fully adapted from official pixel map; data-first overlay**

Original FireRed ROM hack. The region, story, rival, gyms, and battle systems are not a Kanto reskin.

> The repo does **not** contain a FireRed ROM. GitHub Actions clones [pret/pokefirered](https://github.com/pret/pokefirered), runs `tools/apply_asterra_overlay.sh`, and builds a GBA.

## What the built ROM changes

- Town and landmark **names** from the Asterra pixel map (Aster Haven, Eclipse Haven, Seabreeze City, Aurora City, Harbor City, Twilight Town, Stormpeak City, Iceveil Town, Celestia Highlands, Mirage Town, Black Eclipse Zone, Verdant Forest, Snowcrest Cave, Glacier Pass, Tidefall Island, Desert Ruins, Duskwood, Azure Marshes, Crystalwood Forest, Emerald Grove, Frostpeak Mountains, and the other renamed sections)
- **Route 1, Route 2, Verdant Forest** land encounters — Gen-1 only tables themed to Asterra zones (Oddish, Bellsprout, Pidgey, etc.)
- **Professor Lyra** and **Aster Haven** text plus broader city/landmark text renames in opening and major towns
- Installed headers for **Gen I–IX starters**, Nova's type-advantage pick, and Eclipse system flags
- `region_map.c` dungeon name symbols rewritten to match the renamed sections so the GBA links cleanly

Nova's name is fixed. She picks the starter that beats the player's and does not help, heal, or travel with them.

## Official map

[`data/maps/asterra_map_headers.json`](data/maps/asterra_map_headers.json) is the region from the pixel map: 55 maps, start at Aster Haven, central river and bridges, Celestia temple, Frostpeak, Sunspire Desert, both islands, and the Black Eclipse castle. Connections follow that drawing, not FireRed. Visual notes refined for exact building roof color counts, tree density pixel clusters, bridge plank styles and positions, vortex particle density layers, lake boardwalk densities, dock plank angles, snow pixel gradients, gym interiors matching exteriors, residual full site chambers with stair counts, outer vortex gradients, coastal path details, pond network densities, island settlement interiors.

The compiled ROM still walks the FireRed layouts under those new names. Unique block geometry is the next engine step; the headers are the map the game is being built to.

## Also in this repo

- Gym leaders Aurelia, Maren, Solene, Kael, Frost, Vesper, Liora, and Helios — each team mixes generations 1–9
- More route NPCs on Crystalwood, Verdant Forest, Emerald Grove, Azure Marshes, Seabreeze, and Sunspire
- Eclipse Resonance (Mega), Amplification (Dynamax / Gigantamax), and Catalysts (Z-Moves), plus Journey-style wild scaling, a following companion, and town-map warps — designed from the attached journey-v1.0.3.gba mechanisms (Intensity scaling, companion following, open-world QoL), not copied
- Pokémon sprites from [pokesprite](https://msikma.github.io/pokesprite/overview/dex-gen7.html) and [PokéAPI bulk sprites](https://pokeapi.github.io/sprites/bulk.html), fetched by `tools/download_pokemon_sprites.py`
- Original character sheets in `graphics/characters/` (player, Nova, Lyra, gym leaders). They are not FireRed protagonists

## Build

Pushing this branch runs **Build GBA**. Locally, clone pret into `build/pokefirered`, install agbcc, then:

```bash
./tools/apply_asterra_overlay.sh
make -C build/pokefirered -j2
```

Gen 2–9 cannot battle inside vanilla pokefirered. Their data is in the repo; linking them needs an expanded dex base. The overlay does not inject those species, which is what kept earlier builds from compiling.

v11.8 fixes the region_map.c dungeon symbol references (VIRIDIAN_FOREST → VERDANT_FOREST, MT__MOON → SNOWCREST_CAVE, DIGLETT_S_CAVE → CRYSTALWOOD_FOREST, SAFARI_ZONE → EMERALD_GROVE, ROCK_TUNNEL → GLACIER_PASS, SEAFOAM_ISLANDS → TIDEFALL_ISLAND, POK__MON_MANSION → DESERT_RUINS) so the full GBA build can succeed after the display-name renames.
