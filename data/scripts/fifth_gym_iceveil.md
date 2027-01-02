# Fifth Gym — Iceveil Town (Frost / Ice) Script Stubs (v4.1)

Original pret-style event scripts for the fifth Gym in Pokémon Eclipse: Asterra.
Location: Iceveil Town (mountain town nestled against Frostpeak Mountains on the official Asterra Region pixel map).
Leader: Frost (Ice-type, Glacier Badge).
Theme: Mountain isolation, permanent snow, and Eclipse Cycle frost phenomena.
All dialogue original; no Kanto reskins. Rival Nova remains strictly competitive and non-supportive.

## Iceveil Gym Entrance

```
Iceveil_Gym_EventScript_Entrance:
    lockall
    msgbox Iceveil_Text_GymGuide_GlacierSightings, MSGBOX_DEFAULT
    // Original: "The Frostpeak snow never melts. Leader Frost tests if your team can endure the Eclipse Cycle's coldest currents."
    // No tips that reduce the challenge.
    releaseall
    end
```

## Leader Frost Battle

```
Iceveil_Gym_EventScript_Frost:
    lockall
    faceplayer
    msgbox Iceveil_Text_Frost_PreBattle, MSGBOX_DEFAULT
    // Frost: "The cycle freezes more than water here. Can your partners keep moving when the mountains decide to stop you?"
    // Pure competitive challenge; zero supportive language.
    trainerbattle_single TRAINER_FROST_1, Iceveil_Text_Frost_PreBattle, Iceveil_Text_Frost_PostBattle
    // Post-battle: awards Glacier Badge, notes Eclipse frost effects on Ice types.
    giveitem_std ITEM_TM_ICE_BEAM
    setflag FLAG_BADGE05_GET
    msgbox Iceveil_Text_Frost_BadgeAwarded, MSGBOX_DEFAULT
    releaseall
    end
```

## Notes

- Sample team uses Gen 1 Ice-accessible species for current pret/FireRed playability (Seel, Dewgong, etc.). Full Gen 1–9 will follow species expansion.
- Geography follows the official pixel map exactly (Iceveil Town in northern mountains, connected via Glacier Pass and Route 13).
- Pokémon sprites for the Gym team sourced exclusively from https://msikma.github.io/pokesprite/overview/dex-gen7.html and https://pokeapi.github.io/sprites/bulk.html.
- Character overworld for Frost is a fully original design (generate via tools/generate_character_sprite_prompts.py; no reuse of Lorelei or other originals).
- Story remains fully original to the Eclipse Cycle; this Gym tests endurance in isolated highland frost after the Anchor Badge.
