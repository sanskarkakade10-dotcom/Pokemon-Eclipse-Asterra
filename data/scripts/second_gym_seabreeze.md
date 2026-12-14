# Second Gym — Seabreeze City (Maren) Script Stubs (v3.9)

Original pret-style event scripts for the second Gym in Pokémon Eclipse: Asterra.
Location: Seabreeze City (western coastal city with lighthouse on the official Asterra Region pixel map).
Leader: Maren (Flying-type, Gale Badge).
Theme: Coastal winds and lighthouse vantage influenced by Eclipse Cycle air currents.
All dialogue original; no Kanto reskins. Rival Nova remains strictly competitive and non-supportive (may challenge the player on the routes leading here but offers no help or encouragement).

## Seabreeze City Gym Entrance

```
Seabreeze_Gym_EventScript_Entrance:
    lockall
    msgbox Seabreeze_Text_GymGuide_CoastalWinds, MSGBOX_DEFAULT
    // Original: "The winds around Seabreeze have been sharper since the Eclipse Cycle readings spiked. Leader Maren trains her Flying partners against the strongest gusts from the lighthouse."
    // No tips that reduce the challenge.
    releaseall
    end
```

## Leader Maren Battle

```
Seabreeze_Gym_EventScript_Maren:
    lockall
    faceplayer
    msgbox Seabreeze_Text_Maren_PreBattle, MSGBOX_DEFAULT
    // Maren: "The Eclipse Cycle rides the wind. Can your partner stay aloft when the currents turn against you, or will you fall?"
    // Pure competitive challenge; zero supportive language.
    trainerbattle_single TRAINER_MAREN_1, Seabreeze_Text_Maren_PreBattle, Seabreeze_Text_Maren_PostBattle
    // Post-battle: awards Gale Badge, notes how Eclipse phenomena affect Flying types along the western coast.
    giveitem_std ITEM_TM_AERIAL_ACE  // or appropriate early Flying TM
    setflag FLAG_BADGE02_GET
    msgbox Seabreeze_Text_Maren_BadgeAwarded, MSGBOX_DEFAULT
    releaseall
    end
```

## Notes

- Sample team uses Gen 1 Flying-accessible species for current pret/FireRed playability (Pidgey line, Spearow, etc.). Full Gen 1–9 will follow species expansion.
- Geography follows the official pixel map exactly (Seabreeze City on the western coast, connected via Route 11 / coastal paths from Verdant Forest / Aster Haven area).
- Pokémon sprites for the Gym team sourced exclusively from https://msikma.github.io/pokesprite/overview/dex-gen7.html and https://pokeapi.github.io/sprites/bulk.html.
- Character overworld for Maren is a fully original design (generate via tools/generate_character_sprite_prompts.py; no reuse of Falkner or other originals).
- Story remains fully original to the Eclipse Cycle; this Gym tests the player's ability to adapt to regional wind phenomena after the first Tide Badge.
