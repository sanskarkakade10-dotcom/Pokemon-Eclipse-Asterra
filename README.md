# Pokémon Eclipse — Asterra

**Version 5.0 — Completion pass (maximized FireRed implementation)**

Original FireRed ROM-hack. The **built GBA** applies Asterra identity through a real pret overlay — not data-only docs.

> Does **not** contain the original FireRed ROM. CI clones pret/pokefirered, runs `tools/apply_asterra_overlay.sh`, and builds.

## Implemented in the built ROM (v5.0)

- **Region names** from the official Asterra pixel map (towns, routes, caves, Black Eclipse Zone, …)
- **Wild encounters** on multiple early routes + Verdant Forest (Gen 1 Asterra mix)
- **Professor Lyra**, city renames, **gym leader names** (Aurelia → Helios)
- **Rival Nova** (fixed name; party levels bumped via injector)
- **Gym/rival party injection** toward Asterra Gen-1 level curve
- Starter **Gen I–IX data headers** installed for expansion-ready builds

## Design-complete (repo)

Full map headers & blockmaps · trainer/NPC/Nova JSON · character sprite specs & prompts · Eclipse mechanics design · Journey-inspired QoL design · pret injection stubs · layout bridge · species dual-mode docs

## Production limits (cannot be JSON’d away)

See **`docs/COMPLETE_STATUS.md`**:

1. Unique walkable map geometry needs layout.bin + tilesets from blockmaps  
2. Gen 2–9 in battles needs an expanded-dex pret base  
3. Original character pixels need art production  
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

Original Eclipse Cycle story · Competitive progressive Nova · Official Asterra map · Gen 1–9 design · Eclipse battle systems (design) · No FireRed character sprite reuse · Pokémon sprites from pokesprite + PokéAPI bulk only
