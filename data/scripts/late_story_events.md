# Late-Story Event Script Stubs (v5.5)

Original pret-style script sketches for late-game progression in Pokémon Eclipse: Asterra.
Prioritize fully original Eclipse Cycle narrative and a strictly competitive (non-supportive) rival Nova.
All geography and landmarks follow the official Asterra Region pixel map image exactly.

## Black Eclipse Zone Approach — Route 16

```
Route16_EventScript_BlackEclipseApproach:
    lockall
    msgbox Route16_Text_PurpleField, MSGBOX_DEFAULT
    // Original: "Purple energy swirls across the mountains. The dark castle looms ahead. The Cycle's peak is near."
    // Nova appears, racing to the League first.
    applymovement OBJ_EVENT_ID_NOVA, Movement_NovaCompetitive
    waitmovement 0
    msgbox Route16_Text_Nova_Race, MSGBOX_DEFAULT
    // Nova: "I don't need your help. I'll claim the title and control the Cycle myself."
    // Challenges if engaged; no support.
    releaseall
    end
```

## Team Umbra Confrontation Foreshadow

```
BlackEclipse_EventScript_UmbraActivity:
    lockall
    msgbox BlackEclipse_Text_UmbraExperiment, MSGBOX_DEFAULT
    // Original: "Umbra agents are channeling the purple field into the castle. They seek to reshape the Cycle."
    // Player must proceed independently.
    releaseall
    end
```

## Notes

- Dialogue remains original to Asterra / Eclipse Cycle and the provided pixel map landmarks (purple energy field/vortex, dark multi-towered castle, purple mountains).
- Rival name is always Nova. Overlay enforces this.
- Character sprites fully original; Pokémon sprites from pokesprite + PokéAPI bulk.
- Continues Journey-inspired QoL: Eclipse Intensity peaks here; Amplification available in the zone.
