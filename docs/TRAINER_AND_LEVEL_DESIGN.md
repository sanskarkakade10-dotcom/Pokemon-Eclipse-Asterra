# Trainer and Level Design — Asterra Immersion

## Goals

- Make the region feel lived-in: named trainers with original sprites and Gen 1–9 teams on every major route and city.
- Progressive challenge that is fair: levels sit slightly under the next Gym, with Ace/Umbra/Nova higher.
- Nova becomes progressively harder (team size, level, coverage, Eclipse mechanics).
- All human sprites are original (Asterra theme); Pokémon sprites from the two approved sources only.

## Data sources

| File | Purpose |
|------|---------|
| `data/trainers/gym_leaders.json` | 8 Gyms + E4/Champion outline, levels, teams, sprite IDs |
| `data/trainers/npc_trainers.json` | Expanded route/city NPCs and Team Umbra |
| `data/trainers/nova_rival_teams.json` | Full progressive Nova battle set |
| `data/characters/character_sprite_specs.json` | Original design specs for every major character and trainer class |
| `data/mechanics/scaling.json` | Level bands, zone intensity, difficulty goals |

## Level curve (summary)

- Gym 1 (Eclipse Haven): ~12–15
- Gym 2 (Seabreeze): ~17–20
- Gym 3 (Celestia): ~21–25
- Gym 4 (Harbor): ~26–30
- Gym 5 (Iceveil): ~30–34
- Gym 6 (Stormpeak): ~34–38
- Gym 7 (Twilight): ~38–42
- Gym 8 (Aurora): ~42–48
- Elite Four: ~50–60
- Champion Nova: ~58–65

Route trainers sit ~2–4 levels under the upcoming Gym. Ace Trainers and Team Umbra admins approach Gym level.

## Map immersion

The official Asterra Region pixel map remains the sole geography source of truth. Blockmaps, playable layouts, pret stubs, and connection data under `data/maps/` define the physical space. Trainer placement and level design follow the ecological zones and progression paths on that map (Aster Haven → Route 1 → Eclipse Haven → Seabreeze / Celestia → Harbor → northern mountains → Twilight / Aurora → Black Eclipse Zone / League).

## Sprites

- **Pokémon**: https://msikma.github.io/pokesprite/overview/dex-gen7.html and https://pokeapi.github.io/sprites/bulk.html only.
- **Characters / trainers**: Original only. Specs in `character_sprite_specs.json`. Generate prompts via `tools/generate_character_sprite_prompts.py`. No FireRed reuse.

## Next implementation steps

1. Convert trainer JSON into pret trainer tables / scripts.
2. Produce or commission original character sprites from specs.
3. Wire Nova progressive teams into story flags.
4. Optional runtime Eclipse Intensity scaling.
5. Full map layout binaries so the built ROM leaves Kanto geometry.
