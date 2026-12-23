# Full Story Flow — Pokémon Eclipse: Asterra (v16.3)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v16.2 retained through lighthouse approaches, island docks, residual chambers, Steel/Dark/Psychic Aces.]

## Aurora forest approaches, Emerald Grove ponds, residual expansions, additional Aces (v16.3)

### Aurora City — west-coast forest-adjacent warm roof paths competitive Nova race
```
Aurora_EventScript_ForestPathsRaceV163::
	lockall
	msgbox Aurora_Text_ForestPaths, MSGBOX_DEFAULT
	msgbox Aurora_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_AURORA_FOREST_RACE
	releaseall
	end

Aurora_Text_NovaCompetitiveOnly:
	.string "Aurora City west-coast forest-adjacent warm roofs.\n"
	.string "Route 14 approaches, dense tree coverage, coastal path.\n"
	.string "Race me the paths. No help. Beat me.$"
```
Locked to Aurora City warm-roof cluster and Route 14 on the official pixel map.

### Emerald Grove — full southern pond network competitive Nova race
```
Emerald_EventScript_PondNetworkRaceV163::
	lockall
	msgbox Emerald_Text_PondNetwork, MSGBOX_DEFAULT
	msgbox Emerald_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_EMERALD_POND_RACE
	releaseall
	end

Emerald_Text_NovaCompetitiveOnly:
	.string "Emerald Grove southern pond network.\n"
	.string "Small bridges, dense tree coverage, Route 3/6/7 links.\n"
	.string "Race me the ponds. No support.$"
```
Locked to Emerald Grove ponds and bridges on the official pixel map.

### Residual legendary chamber expansions (v16.3)
- Celebi: Crystalwood lake depths + northern perimeter boardwalks with refined densities and highland approaches from Route 13/14.
- Rayquaza: Frostpeak multi-peak summits with distinct peak shapes, exact snow pixel gradients, ice bridge connections, and foothill approaches from Route 15 / Glacier Pass.
- Darkrai: Duskwood lake center + full edge paths with dusk-palette building orientations and Twilight lighthouse approaches.
- Giratina: Black Eclipse castle multi-tower heights + throne room + inner vortex particle density layers, outer field gradients, Route 16 edge approaches.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v16.3)
- Ground Ace near Sunspire Desert / Desert Ruins / Mirage Town (Excadrill, Hippowdon, Ting-Lu)
- Poison Ace near Azure Marshes / Emerald Grove edges (Toxapex, Salazzle, Toxicroak)
- Normal Ace near Aster Haven / Route 1 bridges (Snorlax, Slaking, Indeedee)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, Aurora forest paths, Emerald ponds, lighthouse approaches, island docks, Harbor docks, Glacier edges, Frostpeak foothills, vortex fields, Duskwood paths, and coastal refinements: no guidance or support.

### Journey-inspired QoL deepening (v16.3)
Intensity scaling and companion following extended to Aurora City forest-adjacent paths, Emerald Grove pond network, residual legendary full chambers with refined stair counts / snow gradients / vortex layers / lake centers, and remaining mountain/coastal/desert route edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including lighthouses, ice bridges, snow gradients, dune patterns, dock angles, vortex outer fields, temple stairs, and pond boardwalks.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
