# Pokémon Eclipse — Asterra

**Version 7.8 — Expanded full story flow with additional landmark-tied Nova races (Routes 1/2/3/4/8/11/16/17 refined, islands interiors, Desert Ruins multi-level, Black Eclipse castle approach), more Gen 1-9 NPCs (Bug/Fairy/Ghost/Dragon Aces expanded), refined residual legendary interruptions with competitive Nova, Journey QoL deepening near all residual and post-game sites, overlay v7.8, MAP confirmation v3.3**

Original FireRed ROM-hack. The **built GBA** applies Asterra identity through a real pret overlay — not data-only docs.

> Does **not** contain the original FireRed ROM. CI clones pret/pokefirered, runs `tools/apply_asterra_overlay.sh`, and builds.

## Implemented in the built ROM (v7.8)

- **Region names** from the official Asterra pixel map (all towns, routes 1–19, caves, forests, desert, Black Eclipse Zone, islands) with full visual notes locked to the provided image (v3.3); expanded MAPSEC renames in overlay covering routes and special areas
- **Wild encounters** on multiple early routes + Verdant Forest (Gen 1 Asterra mix); additional route/zone tables scaffolded
- **Professor Lyra**, city renames, **gym leader names** (Aurelia → Helios)
- **Rival Nova** (fixed name; party levels bumped via injector)
- **Gym/rival party injection** toward Asterra Gen-1 level curve
- Starter **Gen I–IX data headers** installed for expansion-ready builds

## Design-complete (repo)

Full map headers (v3.3 with visual notes from official pixel map) & blockmaps · trainer/NPC/Nova JSON · character sprite specs & prompts · Eclipse mechanics design · Journey-inspired QoL design · pret injection stubs · layout bridge · species dual-mode docs · expanded full story flow (v7.8 with detailed Elite Four/Champion Nova stubs, additional refined route Nova races including Routes 1/2/3/4/8/11/16/17, islands interiors, Desert Ruins multi-level, Black Eclipse castle approach, more named Gen 1-9 NPCs, residual legendaries, and Journey QoL ties)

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
