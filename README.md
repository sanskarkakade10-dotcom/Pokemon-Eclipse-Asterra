# Pokémon Eclipse — Asterra

**Version 4.5 — Real game implementation of design data**

Original FireRed-based ROM-hack. CI builds pret/pokefirered and runs `tools/apply_asterra_overlay.sh` so the **built ROM** reflects Asterra data.

> This repository does **not** contain the original Pokémon FireRed ROM.

## What is implemented in the game (built ROM)

When you build (Actions → Build GBA on this branch, or local overlay + make):

1. **Region names** — Aster Haven, Eclipse Haven, Seabreeze City, Harbor City, Celestia Highlands, Stormpeak City, Twilight Town, Aurora City, Tidefall Island, Black Eclipse Zone, Glacier Pass, Snowcrest Cave, Verdant Forest, Routes 1–25 labels, etc.
2. **Wild encounters** — Route 1/2/3/4/22 and Verdant Forest use Asterra Gen-1 tables (Oddish, Bellsprout, Nidoran, Spearow, …).
3. **Professor Lyra** — Oak text replaced in map scripts.
4. **Gym leader names** — Brock→Aurelia, Misty→Maren, Surge→Solene, Erika→Kael, Koga→Frost, Sabrina→Vesper, Blaine→Liora, Giovanni→Helios in map text/scripts.
5. **Gym / rival parties** — `tools/inject_trainers_into_pret.py` rewrites pret trainer party sources toward Asterra level curve and Gen-1 teams; rival levels bumped (Nova progressive difficulty).
6. **Rival identity** — Always **Nova** (defaults and intro prompts).
7. **Headers** — Starter Gen I–IX tables + trainer party header installed under `include/asterra/`.

## Still data / future binary work

- **Unique map geometry** — Blockmaps and pret registration exist; ROM still uses Kanto layout binaries until layout.bin conversion.
- **Gen 2–9 species in battles** — Scaffolded; needs species-expanded pret base. Design JSON already lists them.
- **Original character pixel art** — Specs + prompt pipeline ready; not bundled as FireRed replacements.

See `docs/V4.4_FULL_INTEGRATION.md` and overlay script comments.

## Sprites

- Pokémon: pokesprite + PokéAPI bulk only
- Characters: original designs only (`data/characters/character_sprite_specs.json`)

## How to build

```bash
git clone <pret> build/pokefirered
./tools/apply_asterra_overlay.sh
# then make inside build/pokefirered
```

Or run the **Build GBA** workflow on branch `v4.0-third-gym-script-injection` (and other v4.* branches).

## Design pillars

Original Asterra story · Competitive progressive Nova · Gen 1–9 design · Eclipse Mega/Dynamax/Z · Official pixel map geography · Journey-inspired QoL data
