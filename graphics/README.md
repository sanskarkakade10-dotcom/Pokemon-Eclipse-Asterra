# Graphics

## Pokémon

`graphics/pokemon/pokeapi/` — front sprites from the PokéAPI sprites repository (the files behind https://pokeapi.github.io/sprites/bulk.html).

`graphics/pokemon/pokesprite/` — icons and Gen 8 sprites from https://github.com/msikma/pokesprite (indexed by https://msikma.github.io/pokesprite/overview/dex-gen7.html). Gen 9 has no pokesprite icon yet; those starters use the PokéAPI file.

Refresh with `python3 tools/download_pokemon_sprites.py`.

## Characters

`graphics/characters/` holds original reference sheets:

- `player_asterra.jpg` — player, not Red
- `nova_rival.jpg` — rival Nova, competitive, not a friend
- `professor_lyra.jpg`
- `gym_leaders_aurelia_maren_solene_helios.jpg`

These are new designs. They are not FireRed overworlds and still need conversion to GBA 4bpp before they can replace the engine sprites.

Do not commit a FireRed ROM or a dump of the whole cartridge.
