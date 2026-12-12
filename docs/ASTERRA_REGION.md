# Asterra Region

## Region concept

Asterra is a diverse region shaped by unusual geological and atmospheric activity associated with the Eclipse Cycle.

The region begins in the quiet settlement of **Aster Haven** and gradually expands into forests, coastal settlements, mountain passes, ancient ruins, and areas affected by the Black Eclipse.

This document is the geography source of truth. It is derived from the official Asterra Region pixel map and supersedes earlier provisional names.

## Critical implementation note — size vs FireRed

**The official Asterra pixel map is larger and topologically different from stock FireRed Kanto.**

- It is not a 1:1 remap of Pallet / Viridian / Pewter / Cerulean geometry.
- Name overlays alone on Kanto map IDs will always feel like the original game.
- Full redesign of map headers, connections, blockmaps, region map graphic, and warp tables is required.
- See `docs/MAP_REDESIGN.md` for the locked design decision and phases.

Map IDs in `data/maps/asterra_map_headers.json` are **Asterra-local unique IDs**. Final ROM integration expands pret map tables rather than forcing Kanto layout sizes.

## Official geography (pixel map)

The region is a large island with surrounding smaller islands. Major features from north to south and west to east:

### Northern mountain range
- **Frostpeak Mountains** — high alpine range with permanent snow and ice.
- **Iceveil Town** — mountain town nestled against the peaks.
- **Snowcrest Cave** — ice cave entrance on the upper slopes.
- **Glacier Pass** — primary mountain crossing connecting the highlands to the north.

### Northwest coast
- **Aurora City** — coastal city with distinctive architecture.
- **Route 14** — coastal route linking Aurora City southward.

### Western forests and coast
- **Crystalwood Forest** — dense woodland surrounding a central lake.
- **Verdant Forest** — large southern forest block west of the central river.
- **Seabreeze City** — western port city with lighthouse.
- **Route 11** — coastal approach to Seabreeze City.
- **Route 13** — forest route connecting Crystalwood / Verdant areas northward.

### Central spine
- **Aster Haven** — player starting town (south-central, west of the main river).
- **Route 1** — first route, linking Aster Haven east to Eclipse Haven.
- **Eclipse Haven** — first major story hub and Gym city (central, on the river).
- **Celestia Highlands** — elevated central plateau with temple/city complex.
- **Route 12** — river-adjacent route through the highlands approach.
- **Route 2** — eastern exit from Eclipse Haven toward the marshes and east coast.

### Southern desert and lowlands
- **Sunspire Desert** — arid region southwest of Aster Haven.
- **Desert Ruins** — ancient structures in the desert.
- **Mirage Town** — desert settlement.
- **Route 4** — western desert route.
- **Route 5** — southern coastal approach near Mirage Town.
- **Emerald Grove** — lush area southeast of the central river mouth.
- **Route 6 / Route 7** — southern coastal and grove routes.

### Eastern wetlands and coast
- **Azure Marshes** — extensive wetland system east of Eclipse Haven.
- **Duskwood** — dark forest east of the highlands.
- **Twilight Town** — eastern coastal town.
- **Harbor City** — major southeastern port with lighthouse.
- **Route 3** — coastal route near Harbor City.
- **Route 19** — eastern coastal connection.
- **Route 17 / Route 18** — highland-to-east routes through Duskwood.

### Northeast endgame
- **Stormpeak City** — northern city near the mountain foothills.
- **Route 15 / Route 16** — approaches toward the Black Eclipse Zone.
- **Black Eclipse Zone** — corrupted endgame area dominated by a large dark structure and purple energy field.

### Islands
- **Tidefall Island** — southwestern island settlement.
- **Mistral Isle** — southeastern island settlement.
- Smaller unnamed islets surround the main landmass.

## Starting area (detailed)

### Aster Haven

The player's home and the starting point of the adventure.

Key concepts:

- Player's home
- Professor Lyra's research facility
- Nova's home
- First hints of the Eclipse Cycle
- Route 1 departure point (east)

### Route 1

The first route introduces Asterra's wider Pokémon ecosystem and serves as the first playable showcase for the multi-generation design.

It contains:

- early wild Pokémon
- beginner trainers
- an optional side path
- the first Team Umbra hint
- an environmental clue connected to the Eclipse Cycle

Connects Aster Haven (west) to Eclipse Haven (east).

### Eclipse Haven

The first significant settlement after Aster Haven. It is the first major story hub and the location of the first Gym challenge.

## Ecological zones (design grouping)

1. **Aster Haven countryside** — Aster Haven, Route 1, immediate surrounds
2. **Verdant / Crystalwood forests** — Verdant Forest, Crystalwood Forest, Routes 11–13
3. **Western coast** — Seabreeze City, Aurora City, Route 14
4. **Central highlands & river** — Eclipse Haven, Celestia Highlands, Route 12
5. **Southern desert** — Sunspire Desert, Desert Ruins, Mirage Town, Routes 4–5
6. **Southern lowlands & grove** — Emerald Grove, Routes 6–7
7. **Eastern marshes & coast** — Azure Marshes, Duskwood, Twilight Town, Harbor City, Routes 2–3, 17–19
8. **Northern mountains** — Frostpeak Mountains, Iceveil Town, Glacier Pass, Snowcrest Cave, Stormpeak City, Route 15
9. **Eclipse endgame** — Black Eclipse Zone, Route 16 approach
10. **Islands** — Tidefall Island, Mistral Isle

## Map implementation notes

- Map headers, connections, and warps are defined in `data/maps/asterra_map_headers.json`.
- Connection graph and progression order are maintained there for stub generation and ROM integration.
- Visual style follows Generation III pixel-art conventions (FireRed base).
- **All outdoor maps use Asterra-unique geometry** (`geometry: "asterra_unique"`). Do not assume Kanto tile dimensions.
- New maps use unique map IDs; pret map tables are expanded at integration time.
- Full redesign plan: `docs/MAP_REDESIGN.md`.

Exact layout IDs, event scripts, and encounter tables are added progressively. Playable path priority: Aster Haven → Route 1 → Eclipse Haven (Gym 1) → Seabreeze path (Gym 2) → Celestia (Gym 3) → Harbor (Gym 4) → remaining region and Black Eclipse Zone.
