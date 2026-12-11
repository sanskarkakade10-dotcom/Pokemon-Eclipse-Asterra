# Pokémon Eclipse — Asterra

**Version 2.6 — Real pret integration**

Original FireRed-based ROM-hack project set in the **Asterra** region.

> This repository does **not** contain the original Pokémon FireRed ROM. CI builds against pret/pokefirered and applies Asterra overlays.

## What is different in the v2.6 ROM

If you download the CI artifact from the **v2.6-real-pret-integration** branch (or a merged main after this lands), you should notice:

1. **Location names** — starting town is **ASTER HAVEN**, next city **ECLIPSE HAVEN**, forest **VERDANT FOREST**, league approach **BLACK ECLIPSE ZONE**, and other Asterra names on the region map sections.
2. **Route 1** — wild Pokémon include Oddish, Bellsprout, Nidoran, Spearow (not only Pidgey/Rattata).
3. **Flavor text** — Aster Haven / Professor Lyra in opening-area text where patched.

Map **geometry** is still based on Kanto layouts; full custom maps come later.

## How to get a different-feeling build

1. Open the Actions tab on GitHub for this repo.
2. Run / wait for **Build GBA** on branch `v2.6-real-pret-integration` (or main once merged).
3. Download artifact `Pokemon-Eclipse-Asterra-GBA-build`.
4. Load the `.gba` in an emulator.

Locally (with pret tools):

```bash
git clone <this-repo>
# CI-equivalent:
git clone --depth 1 https://github.com/pret/pokefirered.git build/pokefirered
# build agbcc, then:
./tools/apply_asterra_overlay.sh
(cd build/pokefirered && make -j$(nproc))
```

## Design pillars

- Original Asterra region and Eclipse Cycle story.
- Competitive rival **Nova** (does not support the player).
- Multi-generation Pokémon direction (species expansion is a later milestone).
- Mega Evolution, Dynamax/Gigantamax, Z-Moves planned as Eclipse systems.

## Repository layout

```text
docs/          design, story, roadmap
data/maps/     Asterra map headers (design source of truth)
patches/v2.6/  notes for the first real pret overlay
src/           C headers for starter/rival logic
tools/         apply_asterra_overlay.sh (the integration bridge)
```

## Honest status

Earlier branches were design scaffolding. **v2.6 is the first step where the built ROM is not vanilla FireRed.** Further work: more routes, Nova dialogue, custom layouts, expanded species.
