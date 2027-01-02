# Pokémon Eclipse — Asterra

**Version 7.0 — Deeper residual legendary chambers + expanded island interiors + additional competitive Nova races (overlay v6.7)**

Original FireRed ROM-hack. The **built GBA** applies Asterra identity through a real pret overlay — not data-only docs.

> Does **not** contain the original FireRed ROM. CI clones pret/pokefirered, runs `tools/apply_asterra_overlay.sh`, and builds.

## Implemented in the built ROM (v6.7 overlay)

- **Region names** from the official Asterra pixel map, applied as pret region-map section names: Aster Haven, Eclipse Haven, Seabreeze City, Aurora City, Harbor City, Twilight Town, Stormpeak City, Iceveil Town, Celestia Highlands, Mirage Town, Black Eclipse Zone, Verdant Forest, Snowcrest Cave, Glacier Pass, Tidefall Island, Desert Ruins (routes keep their canonical `ROUTE n` names)
- **Wild encounters** on Route 1, Route 2 and Verdant Forest (Gen 1 Asterra mix — Oddish, Bellsprout and friends)
- **Aster Haven town sign + Professor Lyra** text in Pallet Town and the lab
- Starter **Gen I–IX data headers** installed under `include/asterra/` for expansion-ready builds

Design-ready but **not** applied by the stock CI build (needs an expanded pret base or verified injector): gym leader renames (Aurelia → Helios), rival Nova naming/party tuning (`data/pret_injection/`), gym/rival party injection, unique walkable geometry.

## Design-complete (repo)

Full map headers (v2.5 with tighter visual notes from official pixel map) & blockmaps · trainer/NPC/Nova JSON · character sprite specs & prompts · Eclipse mechanics design · Journey-inspired QoL design · pret injection stubs · layout bridge · species dual-mode docs · expanded early + mid + late + post-game + full story flow (v7.0 with deeper residual chambers, island interiors, and refined landmark-tied Nova races) + island/endgame stubs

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

## Prebuilt ROM (published by CI)

A green `Build GBA` run on a pushed branch (or a manual `workflow_dispatch`) copies its output
back into the repo, so the playable ROM lives in git — no need to dig through the Actions tab:

| Path | What |
|---|---|
| `build/rom/pokefirered.gba` | the built ROM |
| `build/rom/pokefirered.gba.sha256` | checksum (`sha256sum -c pokefirered.gba.sha256`) |
| `build/rom/BUILD_INFO.json` | source commit, pret commit, run link, size, timestamp |

`git log -1 -- build/rom/pokefirered.gba` shows which commit produced the current file.
Publishing is idempotent: a build that reproduces the published ROM publishes nothing (so
docs-only pushes leave the branch head alone), the ROM blob is therefore stored once, and the
publish commit carries `[skip ci]` so it never queues another workflow run.
The same file is also attached to each run as the `Pokemon-Eclipse-Asterra-GBA-build` artifact
(90-day retention); `build/rom/` is the durable copy.

> This is a ROM-hack build (pret/pokefirered + the Asterra overlay) containing Nintendo-derived
> assets, not a Nintendo release. See `build/rom/README.md` and `docs/RELEASE_PROCESS.md`.

## Pillars

Original Eclipse Cycle story · Competitive progressive Nova (never supportive) · Official Asterra map (fully adapted from provided pixel map image) · Gen 1-9 design · Eclipse battle systems (design) · No FireRed character sprite reuse · Pokémon sprites from pokesprite + PokéAPI bulk only
