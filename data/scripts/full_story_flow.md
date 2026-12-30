# Full Story Flow — Pokémon Eclipse: Asterra (v63.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v62.0 retained through Azure Marshes full boardwalk network with precise plank styles and densities, Emerald Grove full pond network with small bridges and path curvatures, Route 6/7 southern approaches, more specialized Grass/Water/Bug/Flying Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Crystalwood Forest full lake perimeter with path curvatures and tree densities, Route 8/10/13 northern and highland approaches, more specialized Grass/Psychic/Fairy Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v63.0)

### Crystalwood Forest — competitive Nova race and lake perimeter stubs
```
Crystalwood_EventScript_LakeRaceV630::
	lockall
	msgbox Crystalwood_Text_LakeApproach, MSGBOX_DEFAULT
	msgbox Crystalwood_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_CRYSTALWOOD_RACE
	releaseall
	end

Crystalwood_Text_NovaCompetitiveOnly:
	.string "Crystalwood Forest full lake perimeter with path curvatures and dense tree coverage, residual interruptions at lake edges and forest depths.\n"
	.string "Race the forest. No support.$"
```
Locked to exact pixel-map Crystalwood Forest with large central lake, northern perimeter, boardwalk densities, and highland connections.

### Route 8, Route 10, and Route 13 — competitive Nova race and approach stubs
```
Route8_EventScript_HighlandApproachRaceV630::
	lockall
	msgbox Route8_Text_HighlandPath, MSGBOX_DEFAULT
	msgbox Route8_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE8_RACE
	releaseall
	end

Route8_Text_NovaCompetitiveOnly:
	.string "Route 8 Crystalwood southern / highlands approach with path curvatures, residual interruptions.\n"
	.string "Race the approach. No support.$"

Route10_EventScript_NorthernRaceV630::
	lockall
	msgbox Route10_Text_NorthernPath, MSGBOX_DEFAULT
	msgbox Route10_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE10_RACE
	releaseall
	end

Route10_Text_NovaCompetitiveOnly:
	.string "Route 10 Crystalwood northern perimeter and lake edges, residual interruptions.\n"
	.string "Race the northern path. No support.$"

Route13_EventScript_GlacierEdgeRaceV630::
	lockall
	msgbox Route13_Text_GlacierApproach, MSGBOX_DEFAULT
	msgbox Route13_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE13_RACE
	releaseall
	end

Route13_Text_NovaCompetitiveOnly:
	.string "Route 13 northern Crystalwood / Glacier Pass edge with tree densities and highland transitions, residual interruptions.\n"
	.string "Race the edge. No support.$"
```
Locked to exact pixel-map Route 8, Route 10, and Route 13 connections to Crystalwood, highlands, and Glacier Pass.

### Additional specialized Gen 1-9 NPC Aces (v63.0)
- Grass/Psychic Ace on Crystalwood lake perimeter (Exeggcute, Alakazam, Celebi, Hatterene, Indeedee)
- Psychic/Fairy Ace near Route 8 highland approaches (Abra, Gardevoir, Espeon, Sylveon, Iron Valiant)
- Fairy/Grass Ace on Route 10 northern paths (Clefairy, Togekiss, Florges, Comfey, Enamorus)
- Grass/Fairy Ace on Route 13 Glacier edge (Oddish, Whimsicott, Lurantis, Tapu Bulu, Ogerpon)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at lake perimeters, highland approaches, northern paths, and Glacier edges: no guidance or support.

### Journey-inspired QoL deepening (v63.0)
Intensity scaling and companion following extended to Crystalwood Forest full lake perimeter, Route 8/10/13 northern and highland approaches, and all prior residual sites. Eclipse Arena rematch notes for the forest and highland areas, with following companions enabled near all refined landmarks including precise path curvatures, tree densities, and lake edges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
