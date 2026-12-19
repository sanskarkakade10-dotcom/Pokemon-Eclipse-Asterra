# Pokémon Eclipse — Asterra

**Version 11.9 — Build GBA green (run 349). Town/city display names from the official Asterra pixel map; data-first overlay; Gen-1 early encounters**

Original FireRed ROM hack. The region, story, rival, gyms, and battle systems are not a Kanto reskin.

> The repo does **not** contain a FireRed ROM. GitHub Actions clones [pret/pokefirered](https://github.com/pret/pokefirered), runs `tools/apply_asterra_overlay.sh`, and builds a GBA.

## What the built ROM changes

- Town and city **names** from the Asterra pixel map: Aster Haven, Eclipse Haven, Seabreeze City, Aurora City, Harbor City, Twilight Town, Stormpeak City, Iceveil Town, Celestia Highlands, Mirage Town, Black Eclipse Zone
- **Route 1, Route 2, Verdant Forest** land encounters — Gen-1 only tables (Oddish, Bellsprout, Pidgey, Caterpie, Weedle, Pikachu, etc.)
- Installed headers for **Gen I–IX starters**, Nova's type-advantage pick, and Eclipse system flags

Dungeon/landmark map sections that are hard-coded in pret's `region_map.c` dungeon table are left with their original display names for now so the GBA links cleanly. Full landmark renames (Verdant Forest, Snowcrest Cave, Glacier Pass, Crystalwood, Emerald Grove, Tidefall, Desert Ruins) are tracked in `data/maps/asterra_map_headers.json` and will be applied when the region-map symbol pipeline is expanded.

Nova's name is fixed. She picks the starter that beats the player's and does not help, heal, or travel with them.

## Official map

[`data/maps/asterra_map_headers.json`](data/maps/asterra_map_headers.json) is the region from the pixel map: 55 maps, start at Aster Haven, central river and bridges, Celestia temple, Frostpeak, Sunspire Desert, both islands, and the Black Eclipse castle. Connections follow that drawing, not FireRed.

The compiled ROM still walks the FireRed layouts under the new town names. Unique block geometry is the next engine step; the headers are the map the game is being built to.

## Also in this repo

- Gym leaders Aurelia, Maren, Solene, Kael, Frost, Vesper, Liora, and Helios — each team mixes generations 1–9
- More route NPCs with Gen 1–9 mixed teams locked to official pixel map landmarks
- Eclipse Resonance (Mega), Amplification (Dynamax / Gigantamax), and Catalysts (Z-Moves), plus Journey-style wild scaling, a following companion, and town-map warps — designed from the attached journey-v1.0.3.gba mechanisms, not copied
- Pokémon sprites from [pokesprite](https://msikma.github.io/pokesprite/overview/dex-gen7.html) and [PokéAPI bulk sprites](https://pokeapi.github.io/sprites/bulk.html)
- Original character sheets in `graphics/characters/` (player, Nova, Lyra, gym leaders)

## Build

Pushing this branch runs **Build GBA**. Locally:

```bash
./tools/apply_asterra_overlay.sh
make -C build/pokefirered -j2
```

Gen 2–9 cannot battle inside vanilla pokefirered. Their data is in the repo; linking them needs an expanded dex base.

v11.9 keeps the overlay limited to town/city renames so `region_map.c` dungeon symbols stay valid and **Build GBA succeeds**.
