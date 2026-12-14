# Changelog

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

## v6.6 — Expanded remaining route events, island stubs, additional NPC trainers, map headers v2.3, overlay v6.6

- Expanded `data/scripts/full_story_flow.md` to v6.6 with additional route-specific competitive Nova race events (Routes 14, 17) and island-specific stubs for Tidefall and Mistral, plus expanded named NPC trainer interactions with Gen 1-9 mixed teams locked to official pixel map landmarks.
- Refined `data/maps/asterra_map_headers.json` to v2.3 with tighter visual notes from the provided official Asterra Region pixel map image.
- Bumped `tools/apply_asterra_overlay.sh` to v6.6 with refined identity notes.
- Updated roadmap, status, README.
- Continues original Eclipse Cycle story, strictly competitive non-supportive Nova, Pokémon sprites from pokesprite + PokéAPI bulk only, fully original character sprites, Gen 1–9, Eclipse Mega/Dynamax/Z, and Journey-inspired QoL adapted from the referenced journey-v1.0.3.gba.
- Map remains fully adapted from the provided official Asterra Region pixel map image.

## v6.5 — Expanded route Nova races, additional NPC trainers, map headers v2.2, overlay v6.5

- Expanded `data/scripts/full_story_flow.md` to v6.5 with additional route-specific competitive Nova race events (Routes 4, 7, 11, 12, 13, 15, 16, 18, 19) and expanded named NPC trainer interactions with Gen 1-9 mixed teams locked to official pixel map landmarks (Crystalwood lake, Duskwood lake, Desert Ruins, Frostpeak peaks, Harbor docks).
- Refined `data/maps/asterra_map_headers.json` to v2.2 with tighter visual notes from the provided official Asterra Region pixel map image (bridge positions/counts, purple vortex extent around multi-towered castle, temple multi-level detail and stairs, forest lake placements, island dock orientations, lighthouse placements, title/compass).
- Bumped `tools/apply_asterra_overlay.sh` to v6.5 with refined identity notes.
- Updated roadmap, status, README.
- Continues original Eclipse Cycle story, strictly competitive non-supportive Nova, Pokémon sprites from pokesprite + PokéAPI bulk only, fully original character sprites, Gen 1–9, Eclipse Mega/Dynamax/Z, and Journey-inspired QoL adapted from the referenced journey-v1.0.3.gba.
- Map remains fully adapted from the provided official Asterra Region pixel map image.

## Earlier

See previous entries.
