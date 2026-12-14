# Nova — Fixed Rival Name

The rival is always **Nova**. The player is not asked to name the rival during the introduction.

## Design

- Nova is a competitive childhood acquaintance from Aster Haven.
- Name is fixed for story consistency and dialogue.
- Starter choice still counters the player's selection (see `src/starter_system/rival_logic.h`).
- **Strictly competitive**: Nova never supports, helps, or befriends the player. All dialogue frames competition, rivalry, and personal ambition. Nova may obstruct or race the player but never assists.

## Implementation (overlay)

`tools/apply_asterra_overlay.sh` (v3.1+):

1. Replaces default rival preset names (Blue / Gary) with **Nova** / **NOVA** in common pret intro and house/lab text files when present.
2. Reframes "What is your rival's name?" style strings to "Your rival is Nova." where those strings exist.
3. Soft-patches `src/new_game.c` default rival name copy when the vanilla Blue default pattern is found.

The player still names **themselves**. Only the rival naming step is removed / fixed.

## Limits

Full skip of the naming-screen *UI* may still require a one-line script change in the pret intro sequence on some pret revisions. Until that lands, the default selection is Nova so choosing the first option (or accepting default) yields Nova in all cases the overlay reaches.
