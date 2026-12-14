# Sprites and Assets

## Pokémon Sprites

Primary sources for Pokémon sprites (front, back, overworld where available):

1. https://msikma.github.io/pokesprite/overview/dex-gen7.html — Pokesprite collection (Gen 7 overview and related pages for earlier generations). Prefer high-quality pixel sprites compatible with GBA scaling.
2. https://pokeapi.github.io/sprites/bulk.html — PokéAPI bulk sprite downloads. Use for official-style sprites across Gen 1–9. Extract and convert as needed.

### Pipeline notes

- Download selected sprites per species used in Asterra encounters and trainer teams via `tools/download_pokemon_sprites.py` (supports `--asterra-core` for a regional Gen 1–9 themed list).
- Convert to GBA-compatible formats (indexed PNG, appropriate palette limits) using tools such as gbagfx or custom scripts.
- Organize under `graphics/pokemon/` by species ID or name.
- Maintain a mapping file for pret integration (species → sprite path).
- Support expanded dex for Gen 1–9 appearances in the region.
- Do not commit redistributed sprite binaries; keep local or generate via licensed sources.

## Character Sprites

All human characters (protagonist options, Nova, Professor Lyra, Gym Leaders, Elite Four, Team Umbra members, key NPCs) must use **newly designed original sprites**.

- Do not reuse or closely imitate FireRed/LeafGreen character sprites.
- Style should match the Asterra Region pixel map aesthetic (clean, distinct silhouettes, region-appropriate clothing and colors).
- Create front, back, and overworld variants as required.
- Store under `graphics/characters/`.
- Specifications and style notes live in `data/characters/character_sprite_specs.json`.
- Use `tools/generate_character_sprite_prompts.py` to generate detailed original design prompts for artists or generation tools.
- Use `tools/generate_character_sprite_stubs.py` to scaffold directories and README notes for each character.

### Character checklist

- [ ] Protagonist male / female options
- [ ] Nova (rival) — competitive silhouette, not friendly
- [ ] Professor Lyra
- [ ] 8 Gym Leaders (one per ecological zone / city)
- [ ] Elite Four + Champion
- [ ] Team Umbra ranks (Grunt, Admin, Leader)
- [ ] Key NPCs (e.g. town mayors, researchers)

## Region Map

The official Asterra Region pixel map is the geography source of truth. All map headers (v1.7), connections, and layout work in `data/maps/asterra_map_headers.json` and related tools are derived from it. No other map design is used. Confirmed locations include Frostpeak Mountains, Iceveil Town, Snowcrest Cave, Glacier Pass, Stormpeak City, Black Eclipse Zone, Aurora City, Crystalwood Forest, Celestia Highlands, Seabreeze City, Verdant Forest, Aster Haven, Eclipse Haven, Sunspire Desert, Desert Ruins, Mirage Town, Emerald Grove, Harbor City, Azure Marshes, Duskwood, Twilight Town, Tidefall Island, Mistral Isle, and Routes 1–19. Visual notes locked to the provided image (title banner, compass, purple vortex/castle, etc.).

## Other assets

Tilesets, UI, and effects should prioritize original Asterra identity while remaining compatible with the FireRed base.
