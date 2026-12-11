# Starter System — Gen I–IX

## Goal

Before the Poké Balls appear, **Professor Lyra asks which generation of starters the player wants**. The player picks a generation (I–IX), then chooses Grass / Fire / Water from that set. Rival **Nova** is fixed by name and receives the type that beats the player.

## Flow

1. Player reaches Professor Lyra’s lab in Aster Haven.
2. Lyra introduces the Eclipse research and the starter gift.
3. **Generation menu** (list Gen I–IX).
4. Player selects a generation.
5. Three Poké Balls show the Grass / Fire / Water starters for that generation.
6. Player chooses one.
7. Nova receives the counter type from the same generation.
8. Story continues to Route 1.

## Generations

| Gen | Grass | Fire | Water |
|-----|-------|------|-------|
| I | Bulbasaur | Charmander | Squirtle |
| II | Chikorita | Cyndaquil | Totodile |
| III | Treecko | Torchic | Mudkip |
| IV | Turtwig | Chimchar | Piplup |
| V | Snivy | Tepig | Oshawott |
| VI | Chespin | Fennekin | Froakie |
| VII | Rowlet | Litten | Popplio |
| VIII | Grookey | Scorbunny | Sobble |
| IX | Sprigatito | Fuecoco | Quaxly |

## Data

- `src/starter_system/starter_sets.h` — all nine sets + labels
- `src/starter_system/rival_logic.h` — Nova type-advantage counter
- Script stubs / design: `data/scripts/starter_generation_menu.md`

## Engine notes

- Stock FireRed only fully supports **Gen I** species in the ROM.
- Gen II–IX need species tables, sprites, and movesets expanded in pret before those options can be given in a playable build.
- The menu and data are Gen I–IX complete so integration is ready as expansion lands; Gen I remains the always-playable path.
