# Full Story Flow — Pokémon Eclipse: Asterra (v15.9)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v15.8 retained through Route 11/13/15 coastal and mountain refinements, residual chambers.]

## Route 5/6/7/16/17/18/19 coastal, desert, highland, and island refinements, residual chamber details, additional Aces (v15.9)

### Route 5 — southern coastal desert edge competitive Nova race
```
Route5_EventScript_SouthernDesertEdgeRaceV159::
	lockall
	msgbox Route5_Text_SouthernDesertEdge, MSGBOX_DEFAULT
	msgbox Route5_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE5_DESERT_EDGE_RACE
	releaseall
	end

Route5_Text_NovaCompetitiveOnly:
	.string "Route 5 southern coastal desert edge.\n"
	.string "Near Mirage Town, dune approaches, coastal path.\n"
	.string "Race me the edge. No help. Beat me.$"
```
Locked to Route 5 southern coastal desert edge near Mirage Town on the official pixel map.

### Route 6 — Emerald Grove approaches competitive Nova race
```
Route6_EventScript_EmeraldGroveApproachRaceV159::
	lockall
	msgbox Route6_Text_EmeraldGroveApproach, MSGBOX_DEFAULT
	msgbox Route6_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE6_EMERALD_RACE
	releaseall
	end

Route6_Text_NovaCompetitiveOnly:
	.string "Route 6 Emerald Grove approaches.\n"
	.string "Pond network edges, small bridges, dense trees.\n"
	.string "Race me the grove. No support.$"
```
Locked to Route 6 Emerald Grove approaches on the official pixel map.

### Route 7 — southern coastal islets competitive Nova race
```
Route7_EventScript_SouthernIsletsRaceV159::
	lockall
	msgbox Route7_Text_SouthernIslets, MSGBOX_DEFAULT
	msgbox Route7_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE7_ISLETS_RACE
	releaseall
	end

Route7_Text_NovaCompetitiveOnly:
	.string "Route 7 southern coastal path.\n"
	.string "Islets, boardwalks, path curvatures.\n"
	.string "Race me the coast. No guidance.$"
```
Locked to Route 7 southern coastal islets on the official pixel map.

### Route 16 — Black Eclipse vortex edge competitive Nova race
```
Route16_EventScript_VortexEdgeRaceV159::
	lockall
	msgbox Route16_Text_VortexEdge, MSGBOX_DEFAULT
	msgbox Route16_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE16_VORTEX_RACE
	releaseall
	end

Route16_Text_NovaCompetitiveOnly:
	.string "Route 16 Black Eclipse approach.\n"
	.string "Outer vortex field, forest edges, gradient start.\n"
	.string "Race me the edge. No help.$"
```
Locked to Route 16 Black Eclipse vortex edge on the official pixel map.

### Route 17 — Celestia temple stairs eastward competitive Nova race
```
Route17_EventScript_TempleStairsRaceV159::
	lockall
	msgbox Route17_Text_TempleStairs, MSGBOX_DEFAULT
	msgbox Route17_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE17_TEMPLE_RACE
	releaseall
	end

Route17_Text_NovaCompetitiveOnly:
	.string "Route 17 Celestia Highlands approach.\n"
	.string "Multi-level temple stairs, highland trees.\n"
	.string "Race me the stairs. No support.$"
```
Locked to Route 17 Celestia temple stairs on the official pixel map.

### Route 18 — Duskwood paths competitive Nova race
```
Route18_EventScript_DuskwoodPathsRaceV159::
	lockall
	msgbox Route18_Text_DuskwoodPaths, MSGBOX_DEFAULT
	msgbox Route18_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE18_DUSKWOOD_RACE
	releaseall
	end

Route18_Text_NovaCompetitiveOnly:
	.string "Route 18 Duskwood full paths.\n"
	.string "Lake edge, dusk-palette orientations to Twilight.\n"
	.string "Race me the woods. No guidance.$"
```
Locked to Route 18 Duskwood paths on the official pixel map.

### Route 19 — full coastal path refinements competitive Nova race
```
Route19_EventScript_FullCoastalRaceV159::
	lockall
	msgbox Route19_Text_FullCoastal, MSGBOX_DEFAULT
	msgbox Route19_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE19_COASTAL_RACE
	releaseall
	end

Route19_Text_NovaCompetitiveOnly:
	.string "Route 19 full coastal path.\n"
	.string "Twilight to Azure to Harbor, lighthouses, docks, boardwalks.\n"
	.string "Race me the coast. No help.$"
```
Locked to Route 19 full coastal path on the official pixel map.

### Residual legendary chamber refinements (v15.9)
- Celebi: Crystalwood lake depths with refined northern perimeter, boardwalk densities, and highland approaches.
- Rayquaza: Frostpeak multi-peak summits with exact snow pixel gradients, distinct peak shapes, foothill approaches, and ice bridge connections.
- Darkrai: Duskwood lake center and full edge paths with dusk-palette building orientations and Route 18 links.
- Giratina: Black Eclipse castle throne room + inner vortex layers with particle density transitions, outer field gradients, and Route 16 edge approaches.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v15.9)
- Ground Ace near Sunspire Desert / Route 4/5 (Groudon, Excadrill, Great Tusk)
- Rock Ace near Glacier Pass / Route 13/15 (Tyranitar, Gigalith, Iron Thorns)
- Steel Ace near Harbor docks / Route 3/19 (Metagross, Aegislash, Kingambit)
- Poison Ace near Azure Marshes / Route 9 (Gengar, Toxapex, Glimmora)
- Normal Ace near Aster Haven / Route 1 (Snorlax, Slaking, Ursaluna)
- Dragon Ace near Celestia Highlands / Route 17 (Dragonite, Garchomp, Baxcalibur)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, Route 5/6/7/16/17/18/19 approaches, desert edges, coastal islets, temple stairs, and vortex outer fields: no guidance or support.

### Journey-inspired QoL deepening (v15.9)
Intensity scaling and companion following extended to Route 5 southern desert edge, Route 6 Emerald Grove approaches, Route 7 southern islets, Route 16 vortex edge, Route 17 temple stairs, Route 18 Duskwood paths, Route 19 full coastal, residual legendary full chambers, and remaining island/desert/highland route edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including lighthouses, ice bridges, snow gradients, dune patterns, and vortex outer fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
