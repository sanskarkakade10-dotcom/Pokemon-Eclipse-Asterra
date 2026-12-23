# Full Story Flow — Pokémon Eclipse: Asterra (v16.4)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v16.3 retained through Aurora forest approaches, Emerald Grove ponds, residual chamber expansions, Ground/Poison/Normal Aces.]

## Tidefall/Mistral island interiors, Route 5/7 coastal desert edges, Fairy/Ghost/Dragon Aces, residual refinements (v16.4)

### Tidefall Island — settlement interiors and dock angles competitive Nova race
```
Tidefall_EventScript_InteriorRaceV164::
	lockall
	msgbox Tidefall_Text_Interiors, MSGBOX_DEFAULT
	msgbox Tidefall_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDFALL_INTERIOR_RACE
	releaseall
	end

Tidefall_Text_NovaCompetitiveOnly:
	.string "Tidefall Island settlement interiors.\n"
	.string "Precise dock plank angles, building clusters, coastal islets.\n"
	.string "Race me the docks. No help. Beat me.$"
```
Locked to Tidefall Island docks and settlements on the official pixel map.

### Mistral Isle — settlement interiors competitive Nova race
```
Mistral_EventScript_InteriorRaceV164::
	lockall
	msgbox Mistral_Text_Interiors, MSGBOX_DEFAULT
	msgbox Mistral_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_MISTRAL_INTERIOR_RACE
	releaseall
	end

Mistral_Text_NovaCompetitiveOnly:
	.string "Mistral Isle settlement interiors.\n"
	.string "Dock orientations, small building clusters, eastern approaches.\n"
	.string "Race me the island. No support.$"
```
Locked to Mistral Isle docks and settlements on the official pixel map.

### Route 5 / Route 7 — coastal desert edges competitive Nova races
```
Route5_EventScript_CoastalDesertRaceV164::
	lockall
	msgbox Route5_Text_CoastalDesert, MSGBOX_DEFAULT
	msgbox Route5_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE5_DESERT_RACE
	releaseall
	end

Route5_Text_NovaCompetitiveOnly:
	.string "Route 5 southern coastal desert edge.\n"
	.string "Sunspire Desert approaches, Mirage Town links, dune patterns.\n"
	.string "Race me the edge. No help.$"
```
Locked to Route 5 and Route 7 coastal paths on the official pixel map.

### Residual legendary chamber refinements (v16.4)
- Celebi: Crystalwood lake depths with refined boardwalk densities and northern highland approaches.
- Rayquaza: Frostpeak multi-peak summits with exact snow pixel gradients and ice bridge connections from Glacier Pass / Route 15.
- Darkrai: Duskwood lake center with dusk-palette path orientations and Twilight lighthouse approaches.
- Giratina: Black Eclipse castle throne room + inner vortex particle density layers, outer field gradients from Route 16.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v16.4)
- Fairy Ace near Celestia Highlands / temple stairs (Gardevoir, Tinkaton, Mimikyu)
- Ghost Ace near Duskwood / Twilight Town (Gengar, Dragapult, Ceruledge)
- Dragon Ace near Black Eclipse Zone / vortex edge (Dragonite, Garchomp, Baxcalibur)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, island interiors, coastal desert edges, Aurora paths, Emerald ponds, lighthouse approaches, Harbor docks, Glacier edges, Frostpeak foothills, vortex fields, and Duskwood paths: no guidance or support.

### Journey-inspired QoL deepening (v16.4)
Intensity scaling and companion following extended to Tidefall/Mistral island interiors with precise dock angles, Route 5/7 coastal desert edges, residual legendary full chambers with refined stair counts / snow gradients / vortex layers / lake centers, and remaining mountain/coastal/desert route edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including lighthouses, ice bridges, snow gradients, dune patterns, dock angles, vortex outer fields, temple stairs, and pond boardwalks.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
