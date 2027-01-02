# Island and Endgame Event Stubs (v5.8)

Original pret-style sketches for Tidefall Island, Mistral Isle, and expanded Black Eclipse Zone approaches.
Geography locked to the official Asterra Region pixel map image (islands with docks/lighthouses, purple vortex/castle).
Strictly competitive non-supportive Nova. Gen 1-9 themed.

## Tidefall Island (southwest)

```
TidefallIsland_EventScript_DockArrival:
    lockall
    msgbox Tidefall_Text_IslandKeeper, MSGBOX_DEFAULT
    // Keeper: "The Cycle's tide reaches even these distant shores. Beware residual energy near the ruins."
    // Wild: island zone mix (Gen 1-9). Nova may race here independently if player delays League.
    releaseall
    end
```

## Mistral Isle (southeast)

```
MistralIsle_EventScript_Lighthouse:
    lockall
    msgbox Mistral_Text_LighthouseKeeper, MSGBOX_DEFAULT
    // Keeper: "The beacon still holds against the purple storm from the northeast. The Cycle grows stronger."
    // Optional competitive Nova encounter if player visits post-badge 6.
    releaseall
    end
```

## Black Eclipse Zone Approach (Route 16 / purple mountains)

```
Route16_EventScript_NovaRace:
    lockall
    faceplayer
    msgbox Route16_Text_Nova_Competitive, MSGBOX_DEFAULT
    // Nova: "You're late. The purple field is already responding to me. Catch up if you can."
    // No assistance offered. Trainer battle optional or race to castle gates.
    // Tied to swirling purple energy field and multi-towered castle on the map.
    releaseall
    end
```

## Notes

- All dialogue original; landmarks match the provided pixel map exactly (island docks, lighthouses, purple vortex/castle).
- Continues original Eclipse Cycle. Pokémon sprites from pokesprite + PokéAPI bulk only.
- Full geometry and Gen 2-9 remain production track.
