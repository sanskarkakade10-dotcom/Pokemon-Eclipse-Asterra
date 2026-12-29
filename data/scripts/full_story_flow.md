# Full Story Flow — Pokémon Eclipse: Asterra (v59.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v58.0 retained through Duskwood purple forest densities and lake edge paths, Crystalwood large central lake perimeter and boardwalk densities, Twilight Town dusk-palette building orientations and lighthouse, Route 18 full paths, more specialized Ghost/Dark/Fairy Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Black Eclipse Zone outer-to-inner vortex gradient and multi-tower castle approaches, Route 16 forest approaches with tree density clusters, more specialized Dark/Ghost/Dragon Gen 1-9 NPCs, residual Giratina interruptions, Journey QoL deepening (v59.0)

### Black Eclipse Zone — competitive Nova race and vortex gradient stubs
```
BlackEclipseZone_EventScript_VortexGradientRaceV590::
	lockall
	msgbox BlackEclipseZone_Text_VortexApproach, MSGBOX_DEFAULT
	msgbox BlackEclipseZone_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_RACE
	releaseall
	end

BlackEclipseZone_Text_NovaCompetitiveOnly:
	.string "Black Eclipse outer-to-inner vortex gradient, multi-tower castle approaches, residual Giratina interruptions at vortex layers and courtyard.\n"
	.string "Race the zone. No support.$"
```
Locked to exact pixel-map Black Eclipse Zone northeast peninsula with extensive purple vortex field, multi-towered castle, gradient from outer field to inner ring, and castle courtyard.

### Route 16 — competitive Nova race and forest approach stubs
```
Route16_EventScript_ForestApproachRaceV590::
	lockall
	msgbox Route16_Text_ForestApproach, MSGBOX_DEFAULT
	msgbox Route16_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE16_RACE
	releaseall
	end

Route16_Text_NovaCompetitiveOnly:
	.string "Route 16 forest approaches with tree density clusters and path curvatures to the outer purple vortex field, residual interruptions along the approach.\n"
	.string "Race the route. No support.$"
```
Locked to exact pixel-map Route 16 connecting through forests to the Black Eclipse Zone outer vortex edge.

### Additional specialized Gen 1-9 NPC Aces (v59.0)
- Dark/Ghost Ace in Black Eclipse outer vortex field (Umbreon, Gengar, Spiritomb, Darkrai, Mimikyu)
- Ghost/Dragon Ace near multi-tower castle approaches (Gengar, Dragapult, Giratina, Hydreigon, Aegislash)
- Dragon/Dark Ace on Route 16 forest approaches (Hydreigon, Tyranitar, Garchomp, Umbreon, Dragapult)
- Poison/Dark Ace in vortex gradient layers (Gengar, Toxapex, Grimmsnarl, Drapion, Spiritomb)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at vortex layers, castle courtyard, forest approaches, and outer field: no guidance or support.

### Journey-inspired QoL deepening (v59.0)
Intensity scaling and companion following extended to Black Eclipse outer-to-inner vortex gradient, multi-tower castle approaches, Route 16 forest approaches with tree density clusters, and all prior residual sites. Eclipse Arena rematch notes for the zone, vortex, castle, and routes, with following companions enabled near all refined landmarks including vortex particle densities and courtyard transitions.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
