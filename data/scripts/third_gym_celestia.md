# Third Gym — Celestia Highlands (Solene) Script Stubs (v4.0)

Original pret-style event scripts for the third Gym in Pokémon Eclipse: Asterra.
Location: Celestia Highlands (elevated central plateau with temple/city complex on the official Asterra Region pixel map).
Leader: Solene (Psychic-type, Astral Badge).
Theme: Temple complex and high-altitude Eclipse sightings.
All dialogue original; no Kanto reskins. Rival Nova remains strictly competitive and non-supportive (may challenge the player on highland routes but offers no help or encouragement).

## Celestia Highlands Gym Entrance

```
Celestia_Gym_EventScript_Entrance:
    lockall
    msgbox Celestia_Text_GymGuide_AstralSightings, MSGBOX_DEFAULT
    // Original: "From the temple heights, the Eclipse Cycle leaves traces in the sky. Leader Solene tests whether your mind can match the clarity of those high-altitude readings."
    // No tips that reduce the challenge.
    releaseall
    end
```

## Leader Solene Battle

```
Celestia_Gym_EventScript_Solene:
    lockall
    faceplayer
    msgbox Celestia_Text_Solene_PreBattle, MSGBOX_DEFAULT
    // Solene: "The Eclipse Cycle speaks in patterns. Can you read them faster than your partner can, or will the highland currents leave you behind?"
    // Pure competitive challenge; zero supportive language.
    trainerbattle_single TRAINER_SOLENE_1, Celestia_Text_Solene_PreBattle, Celestia_Text_Solene_PostBattle
    // Post-battle: awards Astral Badge, notes how Eclipse phenomena affect Psychic types in the highlands.
    giveitem_std ITEM_TM_PSYCHIC
    setflag FLAG_BADGE03_GET
    msgbox Celestia_Text_Solene_BadgeAwarded, MSGBOX_DEFAULT
    releaseall
    end
```

## Notes

- Sample team uses Gen 1 Psychic-accessible species for current pret/FireRed playability (Abra line, etc.). Full Gen 1–9 will follow species expansion.
- Geography follows the official pixel map exactly (Celestia Highlands as the elevated central plateau, connected via Route 12 and highland paths from Eclipse Haven).
- Pokémon sprites for the Gym team sourced exclusively from https://msikma.github.io/pokesprite/overview/dex-gen7.html and https://pokeapi.github.io/sprites/bulk.html.
- Character overworld for Solene is a fully original design (generate via tools/generate_character_sprite_prompts.py; no reuse of Sabrina or other originals).
- Story remains fully original to the Eclipse Cycle; this Gym tests the player's ability to adapt to regional high-altitude phenomena after the Gale Badge.
