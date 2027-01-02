# Changelog

## v7.0 — Deeper residual legendary chambers + expanded island interiors + additional competitive Nova races

- Expanded `data/scripts/full_story_flow.md` to v7.0 with deeper residual legendary site chambers (Celestia temple inner tiers with exact stair counts, Frostpeak multi-peak summits with snow pixel gradients, Duskwood lake center, Crystalwood lake depths, Desert Ruins lowest levels, Black Eclipse castle throne room + inner vortex layers), expanded Tidefall/Mistral island settlement interiors with precise dock angles and building clusters, additional competitive Nova races on remaining routes (3/5/6/8/9/10), and more specialized Gen 1-9 NPCs.
- Refined map headers notes to v2.5 (tighter vortex gradient, stair counts, snow gradients, dock angles).
- Overlay remains data-first v6.7 (symbol sync preserved) for green Build GBA; no breaking changes.
- Continues original Eclipse Cycle story, strictly competitive non-supportive Nova, Pokémon sprites from pokesprite + PokéAPI bulk only, fully original character sprites, Gen 1–9, Eclipse Mega/Dynamax/Z, and Journey-inspired QoL adapted from the referenced journey-v1.0.3.gba.
- Map remains fully adapted from the provided official Asterra Region pixel map image.

## v6.9 — Map headers v2.4 visual precision + story flow landmark refinements

- Refined `data/maps/asterra_map_headers.json` to v2.4 with tighter visual notes from the provided official Asterra Region pixel map image (bridge positions/counts/styles, purple vortex extent and particle density, temple stair counts and multi-level detail, forest lake sizes and tree density clusters, island dock angles, lighthouse and building roof color clusters, title banner/compass).
- Expanded `data/scripts/full_story_flow.md` with additional competitive Nova race events locked to refined landmark details (Route 12 bridge styles, Celestia stair approaches, Black Eclipse vortex gradient, island dock angles).
- Overlay remains data-first v6.7 (symbol sync preserved) for green Build GBA; no breaking changes.
- Continues original Eclipse Cycle story, strictly competitive non-supportive Nova, Pokémon sprites from pokesprite + PokéAPI bulk only, fully original character sprites, Gen 1–9, Eclipse Mega/Dynamax/Z, and Journey-inspired QoL adapted from the referenced journey-v1.0.3.gba.
- Map remains fully adapted from the provided official Asterra Region pixel map image.

## v6.8 — CI publishes the built ROM into `build/rom`

- `Build GBA` now copies its output back into the repo on pushes and manual runs:
  `build/rom/pokefirered.gba`, `build/rom/pokefirered.gba.sha256` and
  `build/rom/BUILD_INFO.json` (source commit, pret commit, run link, size, checksum), committed
  by `github-actions[bot]` to the triggering branch. Pull-request runs only build and upload the
  artifact.
- Publishing is idempotent: a build that reproduces the published checksum commits nothing (so
  docs pushes never move the branch head), the ROM blob is stored once, and the publish commit
  carries `[skip ci]` so it never queues another run. A rejected push is rebased once and retried
  before the job fails.
- Workflow now requests `permissions: contents: write` and checks out full history so the bot can
  push; `build/rom/README.md` documents provenance, verification and the ROM-hack disclaimer.
- `.gitignore` still ignores stray `*.gba` everywhere except the intentionally tracked
  `build/rom/pokefirered.gba`.
- Verified the publish step locally against a scratch repo with a bare remote (4 scenarios):
  fresh publish, no-op re-run, same ROM on a new commit skipping the publish, and a changed ROM
  re-publishing with a valid checksum.

## v6.7 — Build repair: working pret overlay + CI map-header validation

- Fixed the red `Build GBA` workflow. The v6.6 overlay regressed to `sed` edits of
  `include/constants/region_map_sections.h`, a header pret only *generates* during
  the build: before the build the file does not exist (all edits no-ops), and after
  it exists renaming the `MAPSEC_*` constants would break every C reference. The
  step therefore produced a vanilla tree and CI failed at
  “Verify overlay implemented game data”.
- `tools/apply_asterra_overlay.sh` (v6.7) is now data-first and idempotent:
  - renames region-map section **display names** in
    `src/data/region_map/region_map_sections.json`, the jsonproc source for the
    `sMapsecName_*` symbols and the in-game map-name strings;
  - syncs `src/region_map.c` for the dungeon/area sections it hard-references
    (Verdant Forest, Snowcrest Cave, Glacier Pass, Tidefall Island, Desert Ruins);
  - writes Gen-1 Asterra land encounter tables for Route 1, Route 2 and Verdant
    Forest into `src/data/wild_encounters.json`;
  - installs the Gen I–IX starter headers under `include/asterra/` and applies the
    Aster Haven / Prof. Lyra text patches;
  - fails loudly instead of silently skipping when a required pret file is missing.
- CI map-header validation now reads the actual v2.3 schema (`maps` as a list plus
  `starting_map`) instead of the pre-v2.5 dict schema, and asserts the landmark
  maps still exist. `data/maps/asterra_map_headers.json` declares
  `"starting_map": "MAP_ASTER_HAVEN"`.
- Workflow builds also run on `arena/**` branches.

## Earlier

See previous entries.
