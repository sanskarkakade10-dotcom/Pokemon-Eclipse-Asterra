# Full Story Flow Script Stubs (v6.1)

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

## Subsequent Gyms and Nova Races (v6.1 expansion)

- Seabreeze / Maren (Flying): coastal lighthouse beacon tied to Cycle readings; Nova challenges immediately after badge on the docks, then races west without offering route info.
- Celestia Highlands / Solene (Psychic): temple stairs and ancient records; Nova races to the temple independently and claims residual energy first.
- Harbor City / Kael (Steel): docks and industry; Nova claims credit for any residual energy near the lighthouse.
- Iceveil / Frost (Ice): mountain isolation; Nova pushes ahead into Glacier Pass and Snowcrest Cave approaches.
- Stormpeak / Vesper (Electric): purple mountain approach; Nova races toward Black Eclipse field on Route 16.
- Twilight / Liora (Dark): dusk lighthouse and purple forest; Nova non-supportive race through Duskwood.
- Aurora / Helios (Fire): northern light; final pre-League Nova challenge near the colorful buildings.

All gyms use versatile Gen 1-9 teams. After each badge, Nova appears competitively (never offers help, information, or partnership). Dialogue remains original to the Eclipse Cycle and pixel map landmarks.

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

## Island and Side Approaches (v5.9 / v6.1)

Tidefall Island and Mistral Isle docks match the official map (facing mainland). Competitive Nova race events possible on Route 16 approach to the purple field.

## Notes

- All dialogue original; landmarks (central river bridges, temple stairs, lighthouses, purple field/castle, forests, desert ruins, islands) match the provided map image exactly.
- Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena) designed for post-League.
- Full playable geometry, Gen 2-9 battles, original character pixels, and Eclipse engine hooks remain production track (see COMPLETE_STATUS.md).
