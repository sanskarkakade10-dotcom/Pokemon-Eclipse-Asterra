# Full Story Flow — Pokémon Eclipse: Asterra (v16.2)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v16.1 retained through remaining route edges, residual chambers, Electric/Ice/Rock/Water Aces.]

## Seabreeze / Harbor / Twilight lighthouse approaches, island dock precision, residual refinements, additional Aces (v16.2)

### Seabreeze City — west-coast lighthouse competitive Nova race
```
Seabreeze_EventScript_LighthouseRaceV162::
	lockall
	msgbox Seabreeze_Text_LighthouseApproach, MSGBOX_DEFAULT
	msgbox Seabreeze_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SEABREEZE_LIGHTHOUSE_RACE
	releaseall
	end

Seabreeze_Text_NovaCompetitiveOnly:
	.string "Seabreeze City west-coast lighthouse.\n"
	.string "Coastal building cluster, dock approaches, Route 11 link.\n"
	.string "Race me the lighthouse. No help. Beat me.$"
```
Locked to Seabreeze City lighthouse on the official pixel map.

### Harbor City — southeast lighthouse + multi-dock competitive Nova race
```
Harbor_EventScript_LighthouseDocksRaceV162::
	lockall
	msgbox Harbor_Text_LighthouseDocks, MSGBOX_DEFAULT
	msgbox Harbor_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_HARBOR_LIGHTHOUSE_RACE
	releaseall
	end

Harbor_Text_NovaCompetitiveOnly:
	.string "Harbor City southeast lighthouse and multi-dock layouts.\n"
	.string "Industrial building clusters, plank styles, Route 3/19 links.\n"
	.string "Race me the docks. No support.$"
```
Locked to Harbor City lighthouse and docks on the official pixel map.

### Twilight Town — east lighthouse + dusk-palette paths competitive Nova race
```
Twilight_EventScript_LighthousePathsRaceV162::
	lockall
	msgbox Twilight_Text_LighthousePaths, MSGBOX_DEFAULT
	msgbox Twilight_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TWILIGHT_LIGHTHOUSE_RACE
	releaseall
	end

Twilight_Text_NovaCompetitiveOnly:
	.string "Twilight Town east lighthouse and dusk-palette paths.\n"
	.string "Purple building orientations, Route 18/19 links.\n"
	.string "Race me the paths. No guidance.$"
```
Locked to Twilight Town lighthouse on the official pixel map.

### Tidefall Island / Mistral Isle — dock plank angles and settlement clusters
```
Tidefall_EventScript_DockSettlementRaceV162::
	lockall
	msgbox Tidefall_Text_DockSettlement, MSGBOX_DEFAULT
	msgbox Tidefall_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDEFALL_DOCK_RACE
	releaseall
	end

Tidefall_Text_NovaCompetitiveOnly:
	.string "Tidefall Island dock plank angles and settlement clusters.\n"
	.string "Southwest island, precise dock orientation, building counts.\n"
	.string "Race me the island. No help.$"

Mistral_EventScript_DockSettlementRaceV162::
	lockall
	msgbox Mistral_Text_DockSettlement, MSGBOX_DEFAULT
	msgbox Mistral_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_MISTRAL_DOCK_RACE
	releaseall
	end

Mistral_Text_NovaCompetitiveOnly:
	.string "Mistral Isle dock plank angles and settlement clusters.\n"
	.string "Southeast island, precise dock orientation, building counts.\n"
	.string "Race me the isle. No support.$"
```
Locked to Tidefall Island and Mistral Isle docks/settlements on the official pixel map.

### Residual legendary chamber precision (v16.2)
- Celebi: Crystalwood lake center + northern perimeter with refined boardwalk densities and highland approaches.
- Rayquaza: Frostpeak multi-peak summits with distinct peak shapes, exact snow pixel gradients, ice bridge connections, and foothill approaches from Route 15.
- Darkrai: Duskwood lake center + full edge paths with dusk-palette building orientations and Twilight lighthouse approaches.
- Giratina: Black Eclipse castle multi-tower heights + throne room + inner vortex particle density layers, outer field gradients, Route 16 edge approaches.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v16.2)
- Steel Ace near Harbor City / Kael Gym approaches (Metagross, Empoleon, Archaludon)
- Dark Ace near Twilight Town / Duskwood (Umbreon, Hydreigon, Kingambit)
- Psychic Ace near Celestia Highlands / Solene Gym (Alakazam, Gardevoir, Indeedee)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, lighthouse approaches, island docks, Harbor docks, Glacier edges, Frostpeak foothills, vortex fields, Duskwood paths, and coastal refinements: no guidance or support.

### Journey-inspired QoL deepening (v16.2)
Intensity scaling and companion following extended to Seabreeze/Harbor/Twilight lighthouse approaches, Tidefall/Mistral dock settlements, residual legendary full chambers with refined stair counts / snow gradients / vortex layers / lake centers, and remaining mountain/coastal/desert route edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including lighthouses, ice bridges, snow gradients, dune patterns, dock angles, vortex outer fields, and temple stairs.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
