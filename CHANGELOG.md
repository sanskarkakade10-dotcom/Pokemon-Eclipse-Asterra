# Changelog

## v4.5 — Real game implementation of design data

- **`tools/apply_asterra_overlay.sh` v4.5** now implements (not only documents):
  - Expanded mapsec renames (caves, routes, islands, Black Eclipse Zone, …)
  - Wild encounters on Route 1/2/3/4/22 + Verdant Forest
  - Gym leader display name swaps in all map text/scripts
  - City/professor renames across `data/maps/**/text.inc` and `scripts.inc`
  - Calls **`tools/inject_trainers_into_pret.py`** to patch gym/rival parties in pret trainer sources
  - Installs `include/asterra/*` headers and copies pret_injection metadata into the build tree
- Added `tools/inject_trainers_into_pret.py` (Aurelia…Helios parties + Nova level bumps)
- Added `src/trainers/asterra_trainer_parties.h`
- CI: builds on `v4.*` branches; verifies Aster Haven, Eclipse Haven, Seabreeze, Black Eclipse Zone, Oddish/Bellsprout, asterra headers
- README updated to list what the **built ROM** actually changes

## v4.4 — Full integration pass (scaffolding)

Trainer generator, sprite prompts, map registration, species expansion scaffold.

## v4.3 — Immersive trainer/Nova/level design data

## Earlier

See git history.
