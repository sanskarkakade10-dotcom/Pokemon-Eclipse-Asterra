# First Gym — Eclipse Haven (Aurelia) Script Stubs (v3.8)

Original pret-style event scripts for the first Gym in Pokémon Eclipse: Asterra.
Location: Eclipse Haven (central river city on the official Asterra Region pixel map).
Leader: Aurelia (Water-type, Tide Badge).
Theme: River currents influenced by early Eclipse Cycle phenomena.
All dialogue original; no Kanto reskins. Rival Nova remains competitive and non-supportive (may appear outside the Gym but does not help).

## Eclipse Haven Gym Entrance

```
EclipseHaven_Gym_EventScript_Entrance:
    lockall
    msgbox EclipseHaven_Text_GymGuide_EclipseCurrents, MSGBOX_DEFAULT
    // Original: "The river through Eclipse Haven has been running with an odd shimmer lately. Leader Aurelia says it's tied to the Eclipse Cycle readings."
    // Gym guide does not offer help or tips that undermine competition.
    releaseall
    end
```

## Leader Aurelia Battle

```
EclipseHaven_Gym_EventScript_Aurelia:
    lockall
    faceplayer
    msgbox EclipseHaven_Text_Aurelia_PreBattle, MSGBOX_DEFAULT
    // Aurelia: "The Eclipse Cycle stirs the waters. Show me if your partner can ride the currents or be swept away."
    // Competitive framing; no encouragement beyond the challenge.
    trainerbattle_single TRAINER_AURELIA_1, EclipseHaven_Text_Aurelia_PreBattle, EclipseHaven_Text_Aurelia_PostBattle
    // Post-battle: awards Tide Badge, notes Eclipse influence on Water types.
    giveitem_std ITEM_TM_WATER_PULSE  // or appropriate early TM
    setflag FLAG_BADGE01_GET
    msgbox EclipseHaven_Text_Aurelia_BadgeAwarded, MSGBOX_DEFAULT
    releaseall
    end
```

## Notes

- Team uses Gen 1 Water species for current pret/FireRed playability (Squirtle line, Staryu, etc.). Future species expansion will allow Gen 2-9.
- Geography and city placement follow the official pixel map exactly (Eclipse Haven east of Route 1 from Aster Haven).
- Pokémon sprites for the Gym team from pokesprite and PokéAPI bulk sources.
- Character overworld for Aurelia is original design (use character sprite prompts; no reuse of Misty or other originals).
- Story remains fully original to the Eclipse Cycle; Gym is the first formal test of the player's growth against regional phenomena.
