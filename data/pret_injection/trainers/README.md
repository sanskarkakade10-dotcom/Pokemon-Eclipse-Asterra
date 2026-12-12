# Pret trainer injection

Generated from `data/trainers/*.json` by `tools/generate_pret_trainers.py`.

1. Run `python3 tools/generate_pret_trainers.py` after editing trainer JSON.
2. Map SPECIES_* tokens into pret trainer parties (Gen 1 ready now).
3. Copy script stubs into map scripts; set flags on victory.
4. Higher-gen species marked `/* EXPAND */` need species expansion (see `data/species/asterra_species_expansion.json`).

## Contents

- `parties.json` — Gym / NPC / Nova parties
- `trainer_defs.inc.md` — definition stubs
- `scripts/` — per-trainer battle script stubs
- `FLAGS.md` — story flags
