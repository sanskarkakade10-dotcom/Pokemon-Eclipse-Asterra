# Starter generation menu (Lyra lab)

## Dialogue sketch

**Lyra:** Before you choose a partner, tell me which era of starters calls to you. Asterra’s Eclipse has drawn Pokémon from every generation into our research.

**Menu title:** Select a starter generation

Options:

1. Gen I (Kanto)
2. Gen II (Johto)
3. Gen III (Hoenn)
4. Gen IV (Sinnoh)
5. Gen V (Unova)
6. Gen VI (Kalos)
7. Gen VII (Alola)
8. Gen VIII (Galar)
9. Gen IX (Paldea)

**Lyra (after choice):** Good. These three balls hold the [Grass / Fire / Water] partners from that generation. Choose carefully — Nova will not go easy on you.

Then standard three-ball selection; Nova receives type-advantage counter from the same generation (`AsterraGetRivalStarter`).

## pret integration notes

Replace vanilla Oak ball script with:

1. `multichoice` or custom list for generations 0–8.
2. Store choice in a VAR (e.g. `VAR_ASTERRA_STARTER_GEN`).
3. Branch ball species using `gAsterraStarterSets[gen]`.
4. Skip rival naming (already Nova); set rival party species via rival_logic.
