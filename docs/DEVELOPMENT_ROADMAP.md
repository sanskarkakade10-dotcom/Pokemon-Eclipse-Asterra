# Development Roadmap

## Map design (official pixel map)

**Status: complete (source of truth)**

## v4.3 — Immersive trainers, progressive Nova, original sprites, level design

**Status: complete**

## v4.4 — Full integration pass

**Status: current**

Applied in one pass:

1. **Pret trainer/script injection** — generator + parties, defs, script stubs, flags under `data/pret_injection/trainers/`
2. **Original character sprite pipeline** — expanded prompt generator for all Gym Leaders, E4, Umbra, NPCs
3. **Map layout path** — pret registration for all major cities/Gyms/League/Black Eclipse; early-path stubs complete; blockmaps remain source for binaries
4. **Species expansion scaffold** — Gen 1–9 starters and zone priority species in `data/species/asterra_species_expansion.json`

See `docs/V4.4_FULL_INTEGRATION.md`.

## Next (v4.5+)

- Link injection outputs into pret C tables during CI/local build
- Produce original character pixel assets from prompts
- Convert blockmaps → layout.bin + tilesets (leave Kanto geometry)
- Link Gen 1–9 species base and enable non-Gen1 trainer/wild entries
- Wire Eclipse battle mechanics (Mega / Dynamax / Z)
- Playable RC: Aster Haven → League → Black Eclipse resolution

## Long-term goal

Original Asterra story and region, multi-gen ecosystem, advanced battle systems, polished playable ROM distinct from FireRed.
