# Post-Second-Gym Events — Competitive Nova (v4.0)

Original pret-style event script stubs for competitive encounters with rival Nova after the second Gym (Seabreeze City / Gale Badge).
Nova remains strictly competitive with zero supportive dialogue or assistance. These events occur on routes toward Celestia Highlands.

## Route Toward Celestia Highlands — Nova Challenge

```
Route_CelestiaApproach_EventScript_Nova:
    lockall
    faceplayer
    msgbox Route_Text_Nova_PostGaleBadge, MSGBOX_DEFAULT
    // Nova: "Gale Badge already? The Eclipse Cycle doesn't care about your progress. My partner and I are already reading the highland patterns. Catch up or stay below."
    // Strictly competitive; no encouragement, no tips, no joint investigation.
    trainerbattle_single TRAINER_NOVA_POST_GALE, Route_Text_Nova_PostGaleBadge, Route_Text_Nova_PostGaleDefeat
    // After battle, Nova leaves without further interaction or support.
    msgbox Route_Text_Nova_Leaves, MSGBOX_DEFAULT
    // "Don't expect me to wait. The Eclipse phenomena in the highlands won't pause for either of us."
    releaseall
    end
```

## Notes

- Placement aligned to official pixel map: approaches to Celestia Highlands via Route 12 or highland connections from Seabreeze / western routes.
- Continues original Eclipse Cycle story; Nova pursues personal competitive advantage independently.
- Pokémon sprites for Nova's team from the two specified sources only.
- Character sprite for Nova remains fully original (competitive silhouette, no FireRed reuse).
