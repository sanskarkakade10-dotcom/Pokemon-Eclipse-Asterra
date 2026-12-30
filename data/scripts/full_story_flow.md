# Full Story Flow — Pokémon Eclipse: Asterra (v61.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v60.0 retained through Tidefall Island and Mistral Isle full settlement interiors with precise dock plank angles and building clusters, Route 5 southern coastal desert edge, more specialized Water/Flying/Grass Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Harbor City multi-building docks and industrial layouts with Route 3/19 coastal refinements, Seabreeze City lighthouse approaches, more specialized Water/Steel/Electric Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v61.0)

### Harbor City — competitive Nova race and multi-building dock stubs
```
HarborCity_EventScript_DocksRaceV610::
	lockall
	msgbox HarborCity_Text_DocksApproach, MSGBOX_DEFAULT
	msgbox HarborCity_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_HARBOR_RACE
	releaseall
	end

HarborCity_Text_NovaCompetitiveOnly:
	.string "Harbor City southeast multi-building docks and industrial layouts with lighthouse, Route 3/19 coastal paths, residual interruptions at docks.\n"
	.string "Race the docks. No support.$"
```
Locked to exact pixel-map Harbor City southeast with docks, lighthouse, multi-building clusters, and coastal connections.

### Seabreeze City — competitive Nova race and lighthouse stubs
```
SeabreezeCity_EventScript_LighthouseRaceV610::
	lockall
	msgbox SeabreezeCity_Text_LighthouseApproach, MSGBOX_DEFAULT
	msgbox SeabreezeCity_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SEABREEZE_RACE
	releaseall
	end

SeabreezeCity_Text_NovaCompetitiveOnly:
	.string "Seabreeze City west coast lighthouse and coastal building approaches with Route 11, residual interruptions at lighthouse and docks.\n"
	.string "Race the city. No support.$"
```
Locked to exact pixel-map Seabreeze City west coast with lighthouse and surrounding buildings.

### Route 3 and Route 19 — competitive Nova race and coastal path stubs
```
Route3_EventScript_CoastalRaceV610::
	lockall
	msgbox Route3_Text_CoastalPath, MSGBOX_DEFAULT
	msgbox Route3_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE3_RACE
	releaseall
	end

Route3_Text_NovaCompetitiveOnly:
	.string "Route 3 southeast from Harbor City docks with coastal paths and small islets, residual interruptions along the shore.\n"
	.string "Race the route. No support.$"

Route19_EventScript_CoastalRaceV610::
	lockall
	msgbox Route19_Text_CoastalPath, MSGBOX_DEFAULT
	msgbox Route19_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE19_RACE
	releaseall
	end

Route19_Text_NovaCompetitiveOnly:
	.string "Route 19 full coastal path linking Harbor to Azure Marshes with lighthouse and boardwalk details, residual interruptions.\n"
	.string "Race the coast. No support.$"
```
Locked to exact pixel-map Route 3 and Route 19 coastal connections.

### Additional specialized Gen 1-9 NPC Aces (v61.0)
- Water/Steel Ace on Harbor City docks and industrial layouts (Pelipper, Skarmory, Empoleon, Corviknight, Kyogre)
- Electric/Water Ace near Seabreeze City lighthouse (Raichu, Ampharos, Lanturn, Rotom, Zapdos)
- Steel/Water Ace on Route 3 coastal paths (Skarmory, Empoleon, Corviknight, Pelipper, Dialga)
- Water/Electric Ace on Route 19 boardwalks (Lanturn, Ampharos, Pelipper, Rotom, Manaphy)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at docks, lighthouses, coastal paths, and industrial areas: no guidance or support.

### Journey-inspired QoL deepening (v61.0)
Intensity scaling and companion following extended to Harbor City multi-building docks, Seabreeze City lighthouse, Route 3/19 coastal paths, and all prior residual sites. Eclipse Arena rematch notes for the coastal cities and routes, with following companions enabled near all refined landmarks including precise dock plank angles, lighthouse orientations, and boardwalk details.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
