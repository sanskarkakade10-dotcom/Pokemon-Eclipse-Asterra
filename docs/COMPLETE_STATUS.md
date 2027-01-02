# Asterra — Complete Status (v7.0)

## What "complete" means on a FireRed (pret) base

This project is **design-complete** and **overlay-complete** for everything a stock pret/pokefirered tree can accept without replacing the engine. Map headers are now at v2.5 with full visual notes locked to the official Asterra Region pixel map image. Story stubs now cover early, mid, late, post-game (expanded), full story flow (v7.0 with deeper residual chambers, island interiors, remaining route Nova races, and additional NPC trainers), and island/endgame events.

| System | In data | In overlay / built ROM | Needs external base |
|--------|---------|------------------------|---------------------|
| Official Asterra map **names** + visual notes | Yes (v2.5) | **Yes** (expanded MAPSEC including routes/specials) | — |
| Wild encounters (Gen 1 tables, multi-route) | Yes | **Yes** | — |
| Professor Lyra, city text, gym **names** | Yes | **Yes** | — |
| Rival **Nova** identity | Yes | **Yes** | — |
| Gym / rival **party levels & Gen1 species** | Yes | **Yes** (injector) | — |
| Starter Gen I–IX **tables** | Yes | Headers installed | Gen II–IX give needs expansion ROM |
| Trainer / Nova progressive **design JSON** | Yes | Injected where pret parties match | — |
| Unique **map geometry** (non-Kanto layouts) | Blockmaps + pret stubs | Labels only | layout.bin + tilesets pipeline |
| Gen **2–9 species** in wild/trainer battles | Scaffold | Gen1 substitutes in ROM | pokeemerald-expansion / CFRU-class dex |
| Original **character pixels** | Specs + prompts | Not replacing OW graphics packs | Art production + gbagfx |
| Mega / Dynamax / Z as Eclipse systems | Design docs + JSON | Not in battle engine | Engine expansion |
| Full Eclipse Cycle / Umbra / post-game **story scripts** | Script stubs (early + mid + late + postgame expanded + full flow v7.0 + islands) | Partial text renames | Full script.inc rewrite |
| Journey-inspired QoL (scaling, following, Arena) | Design docs | Not in engine | Expanded base + engine hooks |

### Hard limits (cannot be removed by more JSON)

1. **Stock FireRed only ships Gen 1 species and moves.** Enabling Gen 2–9 in battles requires a different decomp base or a full dex expansion project.
2. **Map walkable geometry is layout binaries + tilesets.** We have Asterra sizes, blockmap grids, warps, pret map.json stubs, and visual notes from the official pixel map; converting those to pret `layout.bin` / metatiles is a graphics pipeline, not a text overlay.
3. **Original human sprites** must be drawn or generated as pixels; we do not ship FireRed character graphics under new names. Pokémon sprites come only from pokesprite and PokéAPI bulk.

### What you should treat as finished

- Region identity in the built ROM (names, early–mid wild tables, Lyra, Nova, gym leader names, harder rival/gym parties).
- Full design package: map (with visual fidelity to official pixel map image at v2.5), story (early through full flow v7.0 + islands/endgame expanded), trainers, Nova curve, sprites sources, Eclipse mechanics design, Journey QoL design.
- CI build of a non-vanilla `.gba` with verified overlay.

### What remains as production work (not design)

- Commission/generate character OW + battle sprites from `graphics/characters/prompts/`.
- Run blockmap → tileset → layout.bin conversion and point pret maps at Asterra layouts.
- Fork or use a Gen 1–9 capable base, then point encounter/trainer JSON at real SPECIES_* IDs.
- Implement Eclipse battle hooks and Journey-inspired QoL (Eclipse Intensity scaling, Eclipse Companion following, Eclipse Arena) in that expanded engine.
- Convert consolidated full story flow + island stubs into full script.inc.

This file is the authoritative honesty check so those limits are not rediscovered as surprises.
