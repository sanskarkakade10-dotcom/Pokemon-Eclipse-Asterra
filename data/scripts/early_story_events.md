# Early Story Event Script Stubs (v3.7 expanded)

These are original pret-style script sketches for the opening of Pokémon Eclipse: Asterra.
They prioritize originality and a competitive (non-supportive) rival.
All geography follows the official Asterra Region pixel map.

## Aster Haven — Player Home

```
AsterHaven_PlayerHome_EventScript_WakeUp:
    lockall
    msgbox AsterHaven_Text_WakeUp_EclipseReadings, MSGBOX_DEFAULT
    // Original: "The air feels heavier today. Lyra mentioned unusual Eclipse Cycle readings last night."
    releaseall
    end
```

## Professor Lyra Lab — Starter Selection

```
AsterHaven_LyraLab_EventScript_StarterFlow:
    lockall
    faceplayer
    msgbox AsterHaven_Text_Lyra_EclipseCycleIntro, MSGBOX_DEFAULT
    // Lyra explains the Eclipse Cycle as an ancient Asterra-specific phenomenon documented only in local ruins.
    // Not a reskin of other legendary cycles.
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
    // Nova receives type-advantage counter from same generation.
    trainerbattle_single TRAINER_NOVA_1, AsterHaven_Text_Nova_PreBattle, AsterHaven_Text_Nova_PostBattle
    // Immediate battle challenge. No friendly banter, no offers of assistance.
    setflag FLAG_NOVA_MET
    releaseall
    end
```

## Route 1 Departure

- After leaving Aster Haven east onto Route 1 (official map connection), an early Eclipse anomaly (strange purple shimmer on the path, wild Pokémon behaving oddly) occurs.
- Nova races ahead to claim credit for investigating it.
- Team Umbra grunt appears briefly in the distance, observing but not yet confronting.

## Notes

- All dialogue must remain original to Asterra / Eclipse Cycle.
- Rival name is always Nova (never Blue/Gary). Overlay already enforces this.
- Character overworld sprites must be newly designed (see tools/generate_character_sprite_prompts.py and data/characters/character_sprite_specs.json).
- Pokémon sprites for the chosen starters and early encounters come exclusively from the pokesprite and PokéAPI bulk sources.
- Map layout and connections follow the official Asterra Region pixel map exactly (Aster Haven west of Route 1 to Eclipse Haven).
