# Journey-Inspired Mechanics (adapted for Asterra)

The attached Pokémon Journey (v1.0.3) GBA ROM hack by strey provides modern QoL and systems on a FireRed base. We incorporate selected mechanisms into Pokémon Eclipse: Asterra while preserving the original Eclipse Cycle story, competitive non-supportive Nova, fully adapted official pixel map, Gen 1–9 ecosystem, and Eclipse-themed battle systems.

## Adopted / Adapted Features

### Level Scaling (Wild & Trainers)
- Inspired by Journey's wild scaling option and badge/team-based trainer scaling.
- In Asterra: Eclipse Intensity scaling. Wild levels and trainer teams scale with badges earned and average party level, modulated by local Eclipse Cycle strength (higher near Black Eclipse Zone, ruins, Duskwood, etc.).
- Optional toggle in Options (like Journey). Does not affect legendaries. Works with existing saves.
- Stub: `data/mechanics/scaling.json` (future).

### Following Pokémon
- Journey supports following Pokémon (including Partner Pikachu/Eevee).
- Asterra adaptation: Lead Pokémon follows as an "Eclipse Companion." Visual tint or particle effect during high Eclipse Intensity. Original character sprites remain fully custom; Pokémon sprites from pokesprite + PokéAPI bulk.
- No direct copy of Journey sprites.

### Open-World Flexibility & Fast Travel
- Journey: any gym order, 11 starting areas, Town Map fast travel to visited locations.
- Asterra: Core story follows a suggested path (Aster Haven → Eclipse Haven → Seabreeze → Celestia → Harbor → ... → Black Eclipse approaches) for narrative pacing, but post-first-gym optional routes and scaling allow flexible exploration of the official map (Routes 1–19, islands, forests, deserts).
- Town Map (Asterra Region map) enables fast travel to visited cities/routes once the corresponding flag is set. Escape Rope remains a Key Item. Islands (Tidefall, Mistral) accessible via docks matching the pixel map.

### Character Customization & New Game Options
- Journey: character customization + 58 New Game options (difficulty, Nuzlocke, randomizer, one-type, doubles, inverse, etc.).
- Asterra: Limited original customization (hair/skin/outfit variants generated from original character sprite prompts). New Game menu includes:
  - Eclipse Intensity (affects scaling and mechanics availability)
  - Competitive Mode (harder Nova/teams)
  - Story Mode (standard)
  - Optional challenge flags (Nuzlocke-style, one-type) as post-game or optional.
- All original; no FireRed default sprites.

### Day/Night Cycle & Dynamic Weather
- Already planned; enhance with Eclipse Cycle phases (day, dusk, night, eclipse events) that affect wild encounters, mechanics (Amplification more available at night/eclipse), and visuals matching the Black Eclipse Zone art.

### Other QoL (selective)
- Poké Mart stock upgrades with badges.
- Daily rematches vs trainers/Gym Leaders (Nova rematches competitive).
- Following + overworld wild that shift with time/Eclipse.
- Physical/Special split + Fairy type (via pret expansion).
- Mega (Eclipse Resonance), Dynamax/Gigantamax (Eclipse Amplification), Z-Moves (Eclipse Catalysts) already designed as original Asterra expressions.

## Implementation Notes

- Requires pret expansions (pokeemerald-expansion or firered equivalent, CFRU, etc.) for full systems.
- Current focus: concrete script stubs and data for playable early-to-mid game on the official map, with island/endgame coverage.
- Pokémon sprites exclusively from:
  1. https://msikma.github.io/pokesprite/overview/dex-gen7.html
  2. https://pokeapi.github.io/sprites/bulk.html
- Character sprites: fully original (tools/generate_character_sprite_prompts.py).
- Map: 100% adapted from the provided Asterra Region pixel map image (headers at v1.9 with visual notes).
- Story and Nova: remain original and strictly competitive.

These adaptations increase replayability and modern feel without compromising the unique Eclipse Cycle narrative.
