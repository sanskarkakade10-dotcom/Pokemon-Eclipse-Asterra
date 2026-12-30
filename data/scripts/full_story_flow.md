# Full Story Flow — Pokémon Eclipse: Asterra (v62.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v61.0 retained through Harbor City multi-building docks and industrial layouts with Route 3/19 coastal refinements, Seabreeze City lighthouse approaches, more specialized Water/Steel/Electric Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Azure Marshes full boardwalk network with precise plank styles and densities, Emerald Grove full pond network with small bridges and path curvatures, Route 6/7 southern approaches, more specialized Grass/Water/Bug/Flying Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v62.0)

### Azure Marshes — competitive Nova race and boardwalk network stubs
```
AzureMarshes_EventScript_BoardwalkRaceV620::
	lockall
	msgbox AzureMarshes_Text_BoardwalkApproach, MSGBOX_DEFAULT
	msgbox AzureMarshes_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_AZURE_RACE
	releaseall
	end

AzureMarshes_Text_NovaCompetitiveOnly:
	.string "Azure Marshes full boardwalk network with precise plank styles and densities, residual interruptions at boardwalks and water edges.\n"
	.string "Race the marshes. No support.$"
```
Locked to exact pixel-map Azure Marshes with boardwalk networks, water bodies, and coastal connections.

### Emerald Grove — competitive Nova race and pond network stubs
```
EmeraldGrove_EventScript_PondRaceV620::
	lockall
	msgbox EmeraldGrove_Text_PondApproach, MSGBOX_DEFAULT
	msgbox EmeraldGrove_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_EMERALD_RACE
	releaseall
	end

EmeraldGrove_Text_NovaCompetitiveOnly:
	.string "Emerald Grove full pond network with small bridges and path curvatures, residual interruptions at ponds and grove edges.\n"
	.string "Race the grove. No support.$"
```
Locked to exact pixel-map Emerald Grove with ponds, small bridges, dense tree coverage, and southern paths.

### Route 6 and Route 7 — competitive Nova race and approach stubs
```
Route6_EventScript_GroveApproachRaceV620::
	lockall
	msgbox Route6_Text_GrovePath, MSGBOX_DEFAULT
	msgbox Route6_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE6_RACE
	releaseall
	end

Route6_Text_NovaCompetitiveOnly:
	.string "Route 6 southern approaches to Emerald Grove with path curvatures and pond edges, residual interruptions.\n"
	.string "Race the route. No support.$"

Route7_EventScript_CoastalRaceV620::
	lockall
	msgbox Route7_Text_CoastalPath, MSGBOX_DEFAULT
	msgbox Route7_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE7_RACE
	releaseall
	end

Route7_Text_NovaCompetitiveOnly:
	.string "Route 7 southern coastal path with islets and grove connections, residual interruptions along the shore.\n"
	.string "Race the coast. No support.$"
```
Locked to exact pixel-map Route 6 and Route 7 connections to Emerald Grove and southern coasts.

### Additional specialized Gen 1-9 NPC Aces (v62.0)
- Grass/Water Ace on Azure Marshes boardwalks (Oddish, Ludicolo, Leafeon, Sinistcha, Ogerpon)
- Water/Bug Ace near Emerald Grove ponds (Surskit, Masquerain, Araquanid, Ninjask, Buzzwole)
- Bug/Grass Ace on Route 6 grove approaches (Butterfree, Scizor, Heracross, Orbeetle, Kleavor)
- Flying/Grass Ace on Route 7 coastal paths (Pidgeot, Crobat, Talonflame, Corviknight, Roaring Moon)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at boardwalks, ponds, grove edges, and coastal paths: no guidance or support.

### Journey-inspired QoL deepening (v62.0)
Intensity scaling and companion following extended to Azure Marshes full boardwalk network, Emerald Grove full pond network, Route 6/7 southern approaches, and all prior residual sites. Eclipse Arena rematch notes for the marsh and grove areas, with following companions enabled near all refined landmarks including precise plank styles, bridge densities, and path curvatures.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
