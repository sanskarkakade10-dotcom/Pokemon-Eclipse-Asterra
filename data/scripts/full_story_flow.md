# Full Story Flow — Pokémon Eclipse: Asterra (v49.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v48.0 retained through Duskwood lake edge paths and purple forest densities, Route 18 approaches to Twilight Town, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, etc.]

## Route 16 Black Eclipse approach forests and outer purple vortex field, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v49.0)

### Route 16 / Black Eclipse outer vortex — competitive Nova race and residual stubs
```
Route16_EventScript_VortexApproachRaceV490::
	lockall
	msgbox Route16_Text_ForestVortexApproach, MSGBOX_DEFAULT
	msgbox Route16_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE16_RACE
	releaseall
	end

Route16_Text_NovaCompetitiveOnly:
	.string "Route 16 approach forests with tree density clusters and path curvatures leading to the outer purple vortex field, residual Giratina interruptions at the vortex edge and forest paths.\n"
	.string "Race the forests and outer vortex. No support.$"
```
Locked to exact pixel-map Route 16 forest approaches to the Black Eclipse Zone (tree density clusters, path curvatures), outer purple vortex field gradient layers, residual legendary interruptions at vortex edge and forest paths.

### Additional specialized Gen 1-9 NPC Aces (v49.0)
- Dark/Ghost Ace on Route 16 approach forests and outer vortex edge (Gengar, Umbreon, Mimikyu, Houndoom, Giratina)
- Dragon/Dark Ace on outer vortex field and forest path curvatures (Hydreigon, Tyranitar, Garchomp, Yveltal, Eternatus)
- Ghost/Dragon Ace on residual vortex edge and forest densities (Chandelure, Dragapult, Mimikyu, Dragapult, Giratina)
- Poison/Dark Ace on Route 16 forest edges and vortex approaches (Crobat, Skuntank, Toxicroak, Dragalge, Eternatus)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual vortex edge, forest paths, and legendary chamber sites: no guidance or support.

### Journey-inspired QoL deepening (v49.0)
Intensity scaling and companion following extended to Route 16 Black Eclipse approach forests with tree density clusters and path curvatures, outer purple vortex field gradient layers, residual legendary vortex edge and forest paths, and all prior landmarks. Eclipse Arena rematch notes for endgame vortex zones, residual sites, and residual legendary interruptions, with following companions enabled near all refined landmarks including forest tree clusters, vortex particle layers, and path curvatures.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
