# Pokémon Eclipse — Asterra

**Version 8.2 — Expanded full story flow with additional detailed pret-style competitive Nova races on remaining routes and landmarks (Route 5/6/8/9/10/13/14/15/18, Crystalwood northern edges, Duskwood full paths, Azure Marshes full network refinements, island approaches), more specialized Gen 1-9 NPCs, refined residual legendary interruptions with competitive Nova, Journey QoL deepening, overlay v8.2, MAP confirmation v3.7**

Original FireRed ROM-hack. The **built GBA** applies Asterra identity through a real pret overlay — not data-only docs.

> Does **not** contain the original FireRed ROM. CI clones pret/pokefirered, runs `tools/apply_asterra_overlay.sh`, and builds.

## Implemented in the built ROM (v8.2)

- **Region names** from the official Asterra pixel map (all towns, routes 1–19, caves, forests, desert, Black Eclipse Zone, islands) with full visual notes locked to the provided image (v3.7); expanded MAPSEC renames in overlay covering routes and special areas
- **Wild encounters** on multiple early routes + Verdant Forest (Gen 1 Asterra mix); additional route/zone tables scaffolded
- **Professor Lyra**, city renames, **gym leader names** (Aurelia → Helios)
- **Rival Nova** (fixed name; party levels bumped via injector)
- **Gym/rival party injection** toward Asterra Gen-1 level curve
- Starter **Gen I–IX data headers** installed for expansion-ready builds

## Design-complete (repo)

Full map headers (v3.7 with visual notes from official pixel map) & blockmaps · trainer/NPC/Nova JSON · character sprite specs & prompts · Eclipse mechanics design · Journey-inspired QoL design · pret injection stubs · layout bridge · species dual-mode docs · expanded full story flow (v8.2 with detailed Elite Four/Champion Nova stubs, additional refined and deeper landmark Nova races including remaining routes, residual sites, more named Gen 1-9 NPCs, residual legendaries, and Journey QoL ties)

## Production limits (cannot be JSON’d away)

See **`docs/COMPLETE_STATUS.md`**:

1. Unique walkable map geometry needs layout.bin + tilesets from blockmaps  
2. Gen 2–9 in battles needs an expanded-dex pret base  
3. Original character pixels need art production (Pokémon sprites: pokesprite + PokéAPI bulk only)  
4. Mega/Dynamax/Z need battle-engine work on an expanded base  

## Build

```bash
# CI: Actions → Build GBA on this branch
# Local:
git clone https://github.com/pret/pokefirered.git build/pokefirered
./tools/apply_asterra_overlay.sh
# make inside build/pokefirered after agbcc setup
```

## Pillars

Original Eclipse Cycle story · Competitive progressive Nova (never supportive) · Official Asterra map (fully adapted from provided pixel map image) · Gen 1-9 design · Eclipse battle systems (design) · No FireRed character sprite reuse · Pokémon sprites from pokesprite + PokéAPI bulk only
