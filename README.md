# Pokémon Eclipse — Asterra

**Version 62.0 — Build GBA green. Town/city display names from the official Asterra pixel map; Gen-1 early encounters; expanded story stubs through Azure Marshes full boardwalk network with precise plank styles and densities, Emerald Grove full pond network with small bridges and path curvatures, Route 6/7 southern approaches, more specialized Grass/Water/Bug/Flying Gen 1-9 NPCs, residual interruptions, and Journey QoL deepening**

Original FireRed ROM hack. The region, story, rival, gyms, and battle systems are not a Kanto reskin.

> The repo does **not** contain a FireRed ROM. GitHub Actions clones [pret/pokefirered](https://github.com/pret/pokefirered), runs `tools/apply_asterra_overlay.sh`, and builds a GBA.

## What the built ROM changes

- Town and city **names** from the Asterra pixel map: Aster Haven, Eclipse Haven, Seabreeze City, Aurora City, Harbor City, Twilight Town, Stormpeak City, Iceveil Town, Celestia Highlands, Mirage Town, Black Eclipse Zone
- **Route 1, Route 2, Verdant Forest** land encounters — Gen-1 only tables (Oddish, Bellsprout, Pidgey, Caterpie, Weedle, Pikachu, etc.)
- Installed headers for **Gen I–IX starters**, Nova's type-advantage pick, and Eclipse system flags

Dungeon/landmark map sections that are hard-coded in pret's `region_map.c` dungeon table keep their original display names in the ROM for link safety. Full landmark renames (Verdant Forest, Snowcrest Cave, Glacier Pass, Crystalwood, Emerald Grove, Tidefall, Desert Ruins, …) are design-complete in `data/maps/asterra_map_headers.json` and will be applied when the region-map symbol pipeline supports them.

Nova's name is fixed. She picks the starter that beats the player's and does not help, heal, or travel with them.

## Official map

[`data/maps/asterra_map_headers.json`](data/maps/asterra_map_headers.json) is the region from the pixel map: 55 maps, start at Aster Haven, central river and bridges, Celestia temple, Frostpeak, Sunspire Desert, both islands, and the Black Eclipse castle. Connections follow that drawing, not FireRed.

The compiled ROM still walks the FireRed layouts under the new town names. Unique block geometry is the next engine step.

## Also in this repo

- Gym leaders Aurelia, Maren, Solene, Kael, Frost, Vesper, Liora, and Helios — mixed Gen 1–9 teams
- Route NPCs and specialized Aces with Gen 1–9 teams locked to pixel-map landmarks
- Eclipse Resonance (Mega), Amplification (Dynamax / Gigantamax), Catalysts (Z-Moves), Journey-style wild scaling, following companion, town-map warps — design from journey-v1.0.3.gba mechanisms, not copied
- Pokémon sprites from [pokesprite](https://msikma.github.io/pokesprite/overview/dex-gen7.html) and [PokéAPI bulk](https://pokeapi.github.io/sprites/bulk.html)
- Original character sheets in `graphics/characters/`
- Story stubs in `data/scripts/full_story_flow.md` (v62.0 Azure Marshes full boardwalk network with precise plank styles and densities, Emerald Grove full pond network with small bridges and path curvatures, competitive Nova races + more Gen 1-9 Aces + residual interruptions)

## Build

Pushing this branch runs **Build GBA**. Locally:

```bash
./tools/apply_asterra_overlay.sh
make -C build/pokefirered -j2
```

Gen 2–9 cannot battle inside vanilla pokefirered without an expanded dex. Overlay stays Gen-1 for wilds and limited renames so **Build GBA succeeds**.
