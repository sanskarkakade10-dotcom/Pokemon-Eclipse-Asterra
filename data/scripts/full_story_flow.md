# Full Story Flow — Pokémon Eclipse: Asterra (v54.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v53.0 retained through Frostpeak Mountains multi-peak snow density variations, Snowcrest Cave full multi-chamber ice formations, Glacier Pass ice bridges, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Black Eclipse Zone outer-to-inner vortex gradient, castle courtyard and multi-tower approaches, more specialized Dark/Ghost/Dragon Gen 1-9 NPCs, residual Giratina interruptions, Journey QoL deepening (v54.0)

### Black Eclipse Zone — competitive Nova race and residual stubs
```
BlackEclipse_EventScript_VortexGradientRaceV540::
	lockall
	msgbox BlackEclipse_Text_VortexApproach, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_RACE
	releaseall
	end

BlackEclipse_Text_NovaCompetitiveOnly:
	.string "Black Eclipse Zone outer-to-inner vortex gradient transitions, castle courtyard and multi-tower approaches from Route 16 forest paths, residual Giratina interruptions at vortex layers.\n"
	.string "Race the vortex. No support.$"
```
Locked to exact pixel-map Black Eclipse outer-to-inner purple vortex field, multi-tower castle, Route 16 forest approaches with tree density clusters, residual legendary interruptions at vortex edge and courtyard.

### Additional specialized Gen 1-9 NPC Aces (v54.0)
- Dark/Ghost Ace on Route 16 forest approaches to outer vortex (Umbreon, Gengar, Spiritomb, Darkrai, Giratina)
- Dragon/Dark Ace in outer vortex field (Hydreigon, Darkrai, Dragapult, Tyranitar, Giratina)
- Ghost/Dragon Ace near castle courtyard approaches (Gengar, Dragapult, Spiritomb, Giratina, Hydreigon)
- Poison/Dark Ace on vortex edge paths (Crobat, Umbreon, Toxapex, Gengar, Darkrai)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at vortex layers, courtyard, and castle approaches: no guidance or support.

### Journey-inspired QoL deepening (v54.0)
Intensity scaling and companion following extended to Black Eclipse Zone outer-to-inner vortex gradient, castle courtyard and multi-tower approaches, and all prior residual sites. Eclipse Arena rematch notes for vortex field, castle courtyard, and multi-tower approaches, with following companions enabled near all refined landmarks including vortex transitions and castle approaches.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
