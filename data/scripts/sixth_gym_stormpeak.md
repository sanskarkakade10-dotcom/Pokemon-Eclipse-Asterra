# Sixth Gym — Stormpeak City (Vesper / Electric) Script Stubs (v4.1)

Original pret-style event scripts for the sixth Gym in Pokémon Eclipse: Asterra.
Location: Stormpeak City (northern city near mountain foothills on the official Asterra Region pixel map).
Leader: Vesper (Electric-type, Tempest Badge).
Theme: Storm energy, approaching Black Eclipse influence, and Eclipse Cycle electrical surges.
All dialogue original; no Kanto reskins. Rival Nova remains strictly competitive and non-supportive.

## Stormpeak Gym Entrance

```
Stormpeak_Gym_EventScript_Entrance:
    lockall
    msgbox Stormpeak_Text_GymGuide_TempestSightings, MSGBOX_DEFAULT
    // Original: "Storms gather stronger near the Black Eclipse approaches. Leader Vesper tests if your team can channel the cycle's energy without breaking."
    // No tips that reduce the challenge.
    releaseall
    end
```

## Leader Vesper Battle

```
Stormpeak_Gym_EventScript_Vesper:
    lockall
    faceplayer
    msgbox Stormpeak_Text_Vesper_PreBattle, MSGBOX_DEFAULT
    // Vesper: "The cycle charges the air here. Will your partners conduct it, or will the tempest leave you behind?"
    // Pure competitive challenge; zero supportive language.
    trainerbattle_single TRAINER_VESPER_1, Stormpeak_Text_Vesper_PreBattle, Stormpeak_Text_Vesper_PostBattle
    // Post-battle: awards Tempest Badge, notes Eclipse storm effects on Electric types.
    giveitem_std ITEM_TM_THUNDERBOLT
    setflag FLAG_BADGE06_GET
    msgbox Stormpeak_Text_Vesper_BadgeAwarded, MSGBOX_DEFAULT
    releaseall
    end
```

## Notes

- Sample team uses Gen 1 Electric-accessible species for current pret/FireRed playability (Pikachu line, Voltorb, etc.). Full Gen 1–9 will follow species expansion.
- Geography follows the official pixel map exactly (Stormpeak City in northern mountains, connected via Glacier Pass and Route 15 toward Black Eclipse Zone).
- Pokémon sprites for the Gym team sourced exclusively from https://msikma.github.io/pokesprite/overview/dex-gen7.html and https://pokeapi.github.io/sprites/bulk.html.
- Character overworld for Vesper is a fully original design (generate via tools/generate_character_sprite_prompts.py; no reuse of Lt. Surge or other originals).
- Story remains fully original to the Eclipse Cycle; this Gym tests control of surging energy as the Black Eclipse approaches after the Glacier Badge.
