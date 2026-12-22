# Full Story Flow — Pokémon Eclipse: Asterra (v15.5)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v15.4 retained through Route 4 desert approaches, Emerald Grove pond network, residual chambers.]

## Route 5 desert edge, Mirage Town, Desert Ruins multi-level interiors, island dock refinements, residual chambers, additional Aces (v15.5)

### Route 5 — southern coastal desert edge competitive Nova race
```
Route5_EventScript_DesertEdgeRaceV155::
	lockall
	msgbox Route5_Text_DesertEdge, MSGBOX_DEFAULT
	msgbox Route5_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE5_DESERT_EDGE_RACE
	releaseall
	end

Route5_Text_NovaCompetitiveOnly:
	.string "Route 5 southern coastal desert edge.\n"
	.string "Near Mirage Town and Tidefall approaches.\n"
	.string "Race me the dunes. No help. Beat me.$"
```
Locked to Route 5 southern coastal desert edge near Mirage Town on the official pixel map.

### Mirage Town — desert-edge building clusters competitive Nova race
```
MirageTown_EventScript_BuildingClustersRaceV155::
	lockall
	msgbox MirageTown_Text_Clusters, MSGBOX_DEFAULT
	msgbox MirageTown_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_MIRAGE_CLUSTERS_RACE
	releaseall
	end

MirageTown_Text_NovaCompetitiveOnly:
	.string "Mirage Town desert-edge building clusters.\n"
	.string "Warm roofs, oasis approaches, Route 5/4 connections.\n"
	.string "Race me the clusters. No support.$"
```
Locked to Mirage Town desert-edge building clusters and oasis approaches on the official pixel map.

### Desert Ruins — multi-level temple interiors competitive Nova race
```
DesertRuins_EventScript_MultiLevelInteriorsRaceV155::
	lockall
	msgbox DesertRuins_Text_Interiors, MSGBOX_DEFAULT
	msgbox DesertRuins_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_DESERT_RUINS_INTERIORS_RACE
	releaseall
	end

DesertRuins_Text_NovaCompetitiveOnly:
	.string "Desert Ruins multi-level temple interiors.\n"
	.string "Lowest levels, surrounding dunes, exact stair counts.\n"
	.string "Race me the ruins. No guidance.$"
```
Locked to Desert Ruins multi-level temple interiors and surrounding dunes on the official pixel map.

### Tidefall Island / Mistral Isle — refined dock angles and settlement interiors
```
Tidefall_EventScript_DockRefinementsRaceV155::
	lockall
	msgbox Tidefall_Text_Docks, MSGBOX_DEFAULT
	msgbox Tidefall_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDEFALL_DOCKS_RACE
	releaseall
	end

Tidefall_Text_NovaCompetitiveOnly:
	.string "Tidefall Island and Mistral Isle dock refinements.\n"
	.string "Precise plank angles, building clusters, settlement interiors.\n"
	.string "Race me the docks. No support.$"
```
Locked to Tidefall Island and Mistral Isle precise dock angles and settlement interiors on the official pixel map.

### Residual legendary chamber refinements (v15.5)
- Celebi: Crystalwood lake depths and northern boardwalk perimeter refinements.
- Rayquaza: Frostpeak multi-peak summits with exact snow pixel gradients.
- Darkrai: Duskwood lake center and full edge paths.
- Giratina: Black Eclipse castle throne room + inner vortex layers with particle density.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v15.5)
- Ground Ace near Route 5 desert edge / Mirage Town (Sandslash, Hippowdon, Ting-Lu)
- Rock Ace near Desert Ruins multi-level (Onix, Tyranitar, Garganacl)
- Water Ace near Tidefall/Mistral docks (Blastoise, Empoleon, Quaquaval)
- Flying Ace near island approaches (Pidgeot, Staraptor, Corviknight)
- Fire Ace near desert oases (Arcanine, Infernape, Skeledirge)
- Ghost Ace near residual chambers (Gengar, Chandelure, Flutter Mane)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, desert edges, ruins interiors, and island docks: no guidance or support.

### Journey-inspired QoL deepening (v15.5)
Intensity scaling and companion following extended to Route 5 desert edge, Mirage Town clusters, Desert Ruins multi-level interiors, Tidefall/Mistral dock refinements, residual legendary full chambers, and remaining route edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including desert dunes, ruins stairs, and island docks.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
