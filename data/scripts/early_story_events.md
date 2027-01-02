# Early Story Event Script Stubs (v5.3 expanded)

Original pret-style script sketches for the opening of Pokémon Eclipse: Asterra.
Prioritize fully original Eclipse Cycle narrative and a strictly competitive (non-supportive) rival Nova.
All geography and landmarks follow the official Asterra Region pixel map image exactly.

## Aster Haven — Player Home

```
AsterHaven_PlayerHome_EventScript_WakeUp:
    lockall
    msgbox AsterHaven_Text_WakeUp_EclipseReadings, MSGBOX_DEFAULT
    // Original: "The air feels heavier today. Lyra mentioned unusual Eclipse Cycle readings last night near the river."
    // Ties to the central river conduit visible on the pixel map.
    releaseall
    end
```

## Professor Lyra Lab — Starter Selection

```
AsterHaven_LyraLab_EventScript_StarterFlow:
    lockall
    faceplayer
    msgbox AsterHaven_Text_Lyra_EclipseCycleIntro, MSGBOX_DEFAULT
    // Lyra: "Asterra's Eclipse Cycle is an ancient regional phenomenon. Local ruins and the highland temple record previous cycles. The river acts as a natural conduit. We are not dealing with anything from outside this region."
    // Fully original; not a reskin of other legendary cycles.
    call Asterra_StarterGenerationMenu
    // Player chooses Gen 1-9, then one of three Poké Balls for that generation's starters.
    // Species from src/starter_system/starter_sets.h (National Dex IDs).
    giveitem_std ITEM_POKE_BALL  // or direct give mon with starter species
    msgbox AsterHaven_Text_Lyra_StarterGiven, MSGBOX_DEFAULT
    setflag FLAG_SYS_POKEMON_GET
    // Then Nova enters.
    releaseall
    end
```

## Nova Rival Introduction (competitive only)

```
AsterHaven_LyraLab_EventScript_NovaChallenge:
    lockall
    applymovement OBJ_EVENT_ID_NOVA, Movement_NovaEnter
    waitmovement 0
    msgbox AsterHaven_Text_Nova_CompetitiveIntro, MSGBOX_DEFAULT
    // Nova: "So you finally got a Pokémon. Don't expect any help from me."
    // Nova: "I'll take the one that beats yours. We'll see who actually earns their place in Asterra."
    // Nova: "The Eclipse readings are rising. I'll master whatever comes of it first."
    // Nova receives type-advantage counter from same generation.
    trainerbattle_single TRAINER_NOVA_1, AsterHaven_Text_Nova_PreBattle, AsterHaven_Text_Nova_PostBattle
    // Immediate battle challenge. No friendly banter, no offers of assistance, no shared information.
    setflag FLAG_NOVA_MET
    releaseall
    end
```

## Route 1 Departure and Early Anomaly

```
Route1_EventScript_EclipseAnomaly:
    lockall
    msgbox Route1_Text_PurpleShimmer, MSGBOX_DEFAULT
    // Original: "A faint purple shimmer ripples across the path near the river. Wild Pokémon nearby freeze for a moment."
    // Nova appears ahead, already investigating.
    applymovement OBJ_EVENT_ID_NOVA, Movement_NovaRaceAhead
    waitmovement 0
    msgbox Route1_Text_Nova_ClaimCredit, MSGBOX_DEFAULT
    // Nova: "I saw it first. Whatever this Cycle is producing, I'll claim the strength from it. Stay out of my way."
    // Brief Team Umbra silhouette in the distance observing the river.
    releaseall
    end
```

## Notes

- All dialogue remains original to Asterra / Eclipse Cycle and the provided pixel map landmarks (river conduit, highland temple, coastal beacons, Desert Ruins, Black Eclipse castle/field).
- Rival name is always Nova (never Blue/Gary). Overlay already enforces this.
- Character overworld and battle sprites must be newly designed (see tools/generate_character_sprite_prompts.py and data/characters/character_sprite_specs.json). No FireRed character reuse.
- Pokémon sprites for the chosen starters and early encounters come exclusively from the pokesprite and PokéAPI bulk sources.
- Map layout and connections follow the official Asterra Region pixel map exactly (Aster Haven west of Route 1 to Eclipse Haven, central river, etc.).
