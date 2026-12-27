# Full Story Flow — Pokémon Eclipse: Asterra (v37.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v36.0 retained through Frostpeak Mountains multi-peak approaches, Snowcrest Cave full chambers, Glacier Pass ice bridges, more specialized Gen 1-9 NPCs, etc.]

## Black Eclipse Zone full outer-to-inner vortex gradient and castle courtyard approaches, more specialized Gen 1-9 NPCs, residual Giratina interruptions, Journey QoL deepening (v37.0)

### Black Eclipse Zone / Route 16 / Castle Courtyard — competitive Nova race stubs
```
BlackEclipse_EventScript_VortexGradientRaceV370::
	lockall
	msgbox BlackEclipse_Text_VortexGradientApproaches, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_RACE
	releaseall
	end

BlackEclipse_Text_NovaCompetitiveOnly:
	.string "Black Eclipse Zone full outer-to-inner vortex gradient transitions and castle courtyard approaches, Route 16 forest approaches with tree density clusters and path curvatures.\n"
	.string "Race the vortex. No support.$"
```
Locked to exact pixel-map Black Eclipse purple vortex layers, multi-towered castle, Route 16 approaches.

### Additional specialized Gen 1-9 NPC Aces (v37.0)
- Dark/Ghost Ace on Black Eclipse outer vortex field and Route 16 forests (Umbreon, Gengar, Spiritomb, Darkrai, Mimikyu)
- Dragon/Dark Ace on castle courtyard and inner vortex (Giratina, Hydreigon, Dragapult, Tyranitar, Weavile)
- Psychic/Ghost Ace on residual legendary sites near vortex (Mewtwo, Giratina, Alakazam, Chandelure, Espeon)
- Poison/Dark Ace on vortex edge forests (Crobat, Toxicroak, Skuntank, Amoonguss, Drapion)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual vortex sites, castle courtyard, and forest approaches: no guidance or support.

### Journey-inspired QoL deepening (v37.0)
Intensity scaling and companion following extended to Black Eclipse Zone full outer-to-inner vortex gradient, castle courtyard approaches, Route 16 forest approaches, and all prior landmarks. Eclipse Arena rematch notes for vortex, castle, residual sites, and residual legendary interruptions (especially Giratina), with following companions enabled near all refined landmarks including northeast peninsula edges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
