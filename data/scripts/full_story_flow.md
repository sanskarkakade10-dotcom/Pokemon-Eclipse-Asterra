# Full Story Flow — Pokémon Eclipse: Asterra (v16.1)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v16.0 retained through Tidefall/Mistral interiors, Route 4/8/9/10/12/14 refinements, residual chambers.]

## Remaining route edges, residual chamber refinements, additional Aces (v16.1)

### Route 3 — Harbor City docks and industrial approaches competitive Nova race
```
Route3_EventScript_HarborDocksRaceV161::
	lockall
	msgbox Route3_Text_HarborDocks, MSGBOX_DEFAULT
	msgbox Route3_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE3_DOCKS_RACE
	releaseall
	end

Route3_Text_NovaCompetitiveOnly:
	.string "Route 3 Harbor docks and industrial layouts.\n"
	.string "Multi-building clusters, lighthouse, dock plank styles.\n"
	.string "Race me the docks. No help. Beat me.$"
```
Locked to Route 3 / Harbor City multi-building docks on the official pixel map.

### Route 13 — northern Crystalwood / Glacier Pass edge competitive Nova race
```
Route13_EventScript_GlacierEdgeRaceV161::
	lockall
	msgbox Route13_Text_GlacierEdge, MSGBOX_DEFAULT
	msgbox Route13_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE13_GLACIER_RACE
	releaseall
	end

Route13_Text_NovaCompetitiveOnly:
	.string "Route 13 northern Crystalwood / Glacier Pass edge.\n"
	.string "Ice bridges, snow gradients, foothill approaches.\n"
	.string "Race me the pass. No support.$"
```
Locked to Route 13 Glacier Pass edge on the official pixel map.

### Route 15 — Snowcrest Cave / Frostpeak foothills competitive Nova race
```
Route15_EventScript_FrostpeakFoothillsRaceV161::
	lockall
	msgbox Route15_Text_FrostpeakFoothills, MSGBOX_DEFAULT
	msgbox Route15_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE15_FOOTHILLS_RACE
	releaseall
	end

Route15_Text_NovaCompetitiveOnly:
	.string "Route 15 Snowcrest Cave / Frostpeak foothills.\n"
	.string "Cave entrance, multi-peak approaches, snow density.\n"
	.string "Race me the mountains. No guidance.$"
```
Locked to Route 15 Frostpeak foothills on the official pixel map.

### Route 16 — Black Eclipse outer vortex field competitive Nova race
```
Route16_EventScript_VortexEdgeRaceV161::
	lockall
	msgbox Route16_Text_VortexEdge, MSGBOX_DEFAULT
	msgbox Route16_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE16_VORTEX_RACE
	releaseall
	end

Route16_Text_NovaCompetitiveOnly:
	.string "Route 16 Black Eclipse outer vortex field.\n"
	.string "Purple gradient transitions, castle approach forests.\n"
	.string "Race me the vortex. No help.$"
```
Locked to Route 16 Black Eclipse vortex edge on the official pixel map.

### Route 18 — Duskwood full paths to Twilight competitive Nova race
```
Route18_EventScript_DuskwoodPathsRaceV161::
	lockall
	msgbox Route18_Text_DuskwoodPaths, MSGBOX_DEFAULT
	msgbox Route18_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE18_DUSKWOOD_RACE
	releaseall
	end

Route18_Text_NovaCompetitiveOnly:
	.string "Route 18 Duskwood full paths to Twilight.\n"
	.string "Lake edge, dusk-palette building orientations, lighthouse.\n"
	.string "Race me the paths. No support.$"
```
Locked to Route 18 Duskwood full paths on the official pixel map.

### Route 19 — full coastal path refinements competitive Nova race
```
Route19_EventScript_FullCoastalRaceV161::
	lockall
	msgbox Route19_Text_FullCoastal, MSGBOX_DEFAULT
	msgbox Route19_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE19_COASTAL_RACE
	releaseall
	end

Route19_Text_NovaCompetitiveOnly:
	.string "Route 19 full coastal path.\n"
	.string "Twilight to Azure Marshes to Harbor, lighthouses, boardwalks, docks.\n"
	.string "Race me the coast. No guidance.$"
```
Locked to Route 19 full coastal path on the official pixel map.

### Residual legendary chamber refinements (v16.1)
- Celebi: Crystalwood lake depths with refined northern perimeter, boardwalk densities, highland approaches, and Route 8/10 links.
- Rayquaza: Frostpeak multi-peak summits with exact snow pixel gradients, distinct peak shapes, foothill approaches, ice bridge connections, and Route 15 links.
- Darkrai: Duskwood lake center and full edge paths with dusk-palette building orientations, Route 18 links, and Twilight lighthouse approaches.
- Giratina: Black Eclipse castle throne room + inner vortex layers with particle density transitions, outer field gradients, Route 16 edge approaches, and castle courtyard.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v16.1)
- Electric Ace near Stormpeak City / Route 13 (Raichu, Jolteon, Pawmot)
- Ice Ace near Iceveil Town / Glacier Pass (Froslass, Baxcalibur, Cetitan)
- Rock Ace near Desert Ruins / Route 4 (Tyranitar, Lycanroc, Garganacl)
- Water Ace near Azure Marshes / Route 19 (Swampert, Empoleon, Dondozo)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, Route 3/13/15/16/18/19 approaches, Harbor docks, Glacier edges, Frostpeak foothills, vortex fields, Duskwood paths, and coastal refinements: no guidance or support.

### Journey-inspired QoL deepening (v16.1)
Intensity scaling and companion following extended to Route 3 Harbor docks, Route 13 Glacier Pass edge, Route 15 Frostpeak foothills, Route 16 vortex edge, Route 18 Duskwood paths, Route 19 full coastal, residual legendary full chambers, and remaining mountain/coastal/desert route edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including lighthouses, ice bridges, snow gradients, dune patterns, dock angles, vortex outer fields, and temple stairs.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
