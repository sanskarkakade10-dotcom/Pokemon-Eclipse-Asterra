# Full Story Flow Script Stubs (v6.2)

Original pret-style consolidated sketches covering the complete Eclipse Cycle narrative in Pokémon Eclipse: Asterra.
Strictly competitive non-supportive Nova throughout. Geography locked to the official Asterra Region pixel map image.
Pokémon sprites from pokesprite + PokéAPI bulk; all character sprites original.

## Opening (Aster Haven → Route 1 → Eclipse Haven)

See expanded early_story_events.md for detailed wake-up, Lyra Gen 1-9 starter menu, and Nova's immediate competitive challenge.
Nova always selects the type-advantage counter and races ahead on Route 1 to claim the first Eclipse shimmer near the river bridge.

## Gym 1 — Eclipse Haven / Aurelia (Water)

```
EclipseHaven_Gym_EventScript_AureliaBattle:
    lockall
    faceplayer
    msgbox EclipseHaven_Text_Aurelia_EclipseRiver, MSGBOX_DEFAULT
    // Aurelia: "The river carries the Cycle's pulse. Master its current or be swept aside."
    // Team: progressive Gen 1-9 Water types with Eclipse Resonance expression.
    trainerbattle_single TRAINER_AURELIA_1, EclipseHaven_Text_Aurelia_Pre, EclipseHaven_Text_Aurelia_Post
    setflag FLAG_BADGE01_GET
    // Nova appears outside after, already heading toward Seabreeze without waiting.
    // Nova: "I cleared the river path first. Catch up if you can."
    releaseall
    end
```

## Gym 2 — Seabreeze City / Maren (Flying)

```
Seabreeze_Gym_EventScript_MarenBattle:
    lockall
    faceplayer
    msgbox Seabreeze_Text_Maren_LighthouseCycle, MSGBOX_DEFAULT
    // Maren: "The lighthouse beacon reads the Cycle's winds. Soar with them or fall."
    trainerbattle_single TRAINER_MAREN_1, Seabreeze_Text_Maren_Pre, Seabreeze_Text_Maren_Post
    setflag FLAG_BADGE02_GET
    // Nova races to the docks immediately after, challenges, then heads west without route advice.
    // Nova: "The coastal path is mine. Don't expect me to wait."
    releaseall
    end
```

## Gym 3 — Celestia Highlands / Solene (Psychic)

```
Celestia_Gym_EventScript_SoleneBattle:
    lockall
    faceplayer
    msgbox Celestia_Text_Solene_TempleStairs, MSGBOX_DEFAULT
    // Solene: "The temple stairs hold ancient Cycle records. Only the focused may ascend."
    trainerbattle_single TRAINER_SOLENE_1, Celestia_Text_Solene_Pre, Celestia_Text_Solene_Post
    setflag FLAG_BADGE03_GET
    // Nova independently claims residual energy on the stairs first.
    // Nova: "I reached the temple peak before you. The records confirm my lead."
    releaseall
    end
```

## Subsequent Gyms and Nova Races (v6.2 expansion)

- Harbor City / Kael (Steel): docks and industry near lighthouse; Nova claims residual energy near the structure then races onward.
- Iceveil / Frost (Ice): mountain isolation at Frostpeak base; Nova pushes into Glacier Pass and Snowcrest Cave approaches alone.
- Stormpeak / Vesper (Electric): purple mountain approach; Nova races toward Black Eclipse field on Route 16.
- Twilight / Liora (Dark): dusk lighthouse and purple Duskwood; Nova non-supportive race through the forest.
- Aurora / Helios (Fire): northern colorful buildings near mountain edge; final pre-League Nova challenge.

All gyms use versatile Gen 1-9 teams. After each badge, Nova appears competitively (never offers help, information, or partnership). Dialogue remains original to the Eclipse Cycle and pixel map landmarks (river bridges, temple stairs, lighthouses, purple field/castle, forests, desert, islands).

## League and Champion Nova

```
League_EventScript_ChampionNova:
    lockall
    msgbox League_Text_Nova_ChampionClaim, MSGBOX_DEFAULT
    // Nova: "I reached the League first. The Cycle's strength belongs to the one who takes it. Prove you can match me."
    // No supportive lines. Full progressive team with Eclipse Mega/Dynamax/Z expressions.
    trainerbattle_single TRAINER_NOVA_CHAMPION, League_Text_Nova_PreFinal, League_Text_Nova_PostFinal
    setflag FLAG_IS_CHAMPION
    // Umbra confrontation follows in Black Eclipse Zone castle.
    releaseall
    end
```

## Black Eclipse Zone / Umbra Resolution

Tied to the purple energy vortex (significant extent) and multi-towered castle on the pixel map. Original Eclipse Cycle ideology confrontation. Residual legendaries appear only in post-game.

## Island and Side Approaches (v5.9 / v6.2)

Tidefall Island and Mistral Isle docks match the official map (facing mainland). Competitive Nova race events possible on Route 16 approach to the purple field.

## Notes

- All dialogue original; landmarks (central river bridges, temple stairs, lighthouses, purple field/castle, forests, desert ruins, islands) match the provided map image exactly.
- Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena) designed for post-League.
- Full playable geometry, Gen 2-9 battles, original character pixels, and Eclipse engine hooks remain production track (see COMPLETE_STATUS.md).
