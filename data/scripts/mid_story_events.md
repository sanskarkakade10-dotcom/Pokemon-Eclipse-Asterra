# Mid-Story Event Script Stubs (v5.4)

Original pret-style script sketches for mid-game progression in Pokémon Eclipse: Asterra.
Prioritize fully original Eclipse Cycle narrative and a strictly competitive (non-supportive) rival Nova.
All geography and landmarks follow the official Asterra Region pixel map image exactly.

## Post-First Gym — Route 2 / Eclipse Intensity Rise

```
Route2_EventScript_EclipseIntensity:
    lockall
    msgbox Route2_Text_IntensityRise, MSGBOX_DEFAULT
    // Original: "The river's surface ripples with faint purple light. Wild Pokémon seem more aggressive near the bridges."
    // Nova appears, already testing his team against local wilds.
    applymovement OBJ_EVENT_ID_NOVA, Movement_NovaCompetitive
    waitmovement 0
    msgbox Route2_Text_Nova_NoSupport, MSGBOX_DEFAULT
    // Nova: "Don't slow me down. The Cycle is strengthening. I'll be the one who masters it."
    // No offers of help; challenges if player engages.
    releaseall
    end
```

## Celestia Highlands Approach — Temple Foreshadow

```
Route12_EventScript_TempleForeshadow:
    lockall
    msgbox Route12_Text_TempleStairs, MSGBOX_DEFAULT
    // Original: "Stairs climb toward the highland temple complex. Ancient markings glow faintly under the Cycle's influence."
    // Brief Team Umbra activity near the river bridge.
    releaseall
    end
```

## Seabreeze City — Coastal Beacon

```
Seabreeze_EventScript_LighthouseClue:
    lockall
    msgbox Seabreeze_Text_BeaconHistory, MSGBOX_DEFAULT
    // Original: "The lighthouse once warned of Eclipse anomalies along the western coast."
    // Nova races to the next challenge independently.
    releaseall
    end
```

## Notes

- Dialogue remains original to Asterra / Eclipse Cycle and the provided pixel map landmarks (river conduit, highland temple stairs, coastal lighthouses, desert ruins, Black Eclipse purple field/castle).
- Rival name is always Nova. Overlay enforces this.
- Character sprites fully original; Pokémon sprites from pokesprite + PokéAPI bulk.
- Continues Journey-inspired QoL: Eclipse Intensity scaling available post-gym1; Eclipse Companion following lead Pokémon.
