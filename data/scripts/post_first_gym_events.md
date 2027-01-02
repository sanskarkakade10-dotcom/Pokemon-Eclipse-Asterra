# Post-First Gym Story Event Stubs (v3.9)

Original pret-style events continuing the Eclipse Cycle story after the Tide Badge (Eclipse Haven).
Focus: Competitive Nova encounter on the route toward Seabreeze / western coast, Team Umbra foreshadowing, and Eclipse phenomenon observations.
Nova never supports or assists the player.

## Route Toward Seabreeze — Nova Competitive Challenge

```
RouteWest_EventScript_NovaPostTide:
    lockall
    faceplayer
    msgbox RouteWest_Text_Nova_CompetitiveTaunt, MSGBOX_DEFAULT
    // Nova: "You got the Tide Badge? Don't think that means anything. The Eclipse Cycle doesn't care about badges, and neither do I. Let's settle this properly."
    // Strictly competitive; no congratulations, no offers of help, no friendship framing.
    trainerbattle_single TRAINER_NOVA_2, RouteWest_Text_Nova_CompetitiveTaunt, RouteWest_Text_Nova_PostBattle
    // After battle Nova leaves without further dialogue or support.
    releaseall
    end
```

## Notes

- Reinforces original story: Eclipse Cycle is unique to Asterra; Team Umbra seeks to harness it for their own ends.
- Map path follows official pixel map: from Eclipse Haven westward through forests/routes toward Seabreeze City.
- Character sprites for Nova remain original competitive design.
- Pokémon sprites continue from the two specified sources.
