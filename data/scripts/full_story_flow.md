# Full Story Flow — Pokémon Eclipse: Asterra (v31.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v30.0 retained through Route 19 full coastal path refinements, Emerald Grove full pond network, deeper residual chambers, more specialized Gen 1-9 NPCs, etc.]

## Crystalwood Forest full lake perimeter, Duskwood full paths, Azure Marshes full boardwalk network, Desert Ruins multi-level, Glacier Pass, Snowcrest Cave, islands interiors, more specialized Gen 1-9 NPCs, Journey QoL deepening (v31.0)

### Crystalwood Forest — competitive Nova race stubs
```
Crystalwood_EventScript_FullLakePerimeterRaceV310::
	lockall
	msgbox Crystalwood_Text_FullLakePerimeterBoardwalks, MSGBOX_DEFAULT
	msgbox Crystalwood_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_CRYSTALWOOD_LAKE_RACE
	releaseall
	end

Crystalwood_Text_NovaCompetitiveOnly:
	.string "Crystalwood Forest large central lake full northern perimeter with boardwalk densities, dense tree coverage, and path curvatures toward Aurora and highlands.\n"
	.string "Race the lake. No help.$"
```
Locked to exact pixel-map Crystalwood large lake, northern perimeter, boardwalks, residual Celebi site in lake depths.

### Duskwood — competitive Nova race stubs
```
Duskwood_EventScript_FullPathsRaceV310::
	lockall
	msgbox Duskwood_Text_FullEdgePathsLake, MSGBOX_DEFAULT
	msgbox Duskwood_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_DUSKWOOD_PATHS_RACE
	releaseall
	end

Duskwood_Text_NovaCompetitiveOnly:
	.string "Duskwood full edge paths and lake approaches with precise tree density clusters, purple forest paths to Twilight, residual Darkrai site at lake center.\n"
	.string "Race the dusk. No support.$"
```
Locked to exact pixel-map Duskwood smaller eastern lake, full edge paths, Route 17/18 connections.

### Azure Marshes — competitive Nova race stubs
```
AzureMarshes_EventScript_FullBoardwalkNetworkRaceV310::
	lockall
	msgbox AzureMarshes_Text_FullBoardwalkWetlands, MSGBOX_DEFAULT
	msgbox AzureMarshes_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_AZURE_BOARDWALK_RACE
	releaseall
	end

AzureMarshes_Text_NovaCompetitiveOnly:
	.string "Azure Marshes full boardwalk network and wetland densities with ponds, small bridges off the central river, and coastal marsh paths.\n"
	.string "Race the marshes. No help.$"
```
Locked to exact pixel-map Azure Marshes boardwalks, wetlands, Route 2/19 connections.

### Desert Ruins — competitive Nova race stubs
```
DesertRuins_EventScript_MultiLevelInteriorsRaceV310::
	lockall
	msgbox DesertRuins_Text_MultiLevelLowestFloors, MSGBOX_DEFAULT
	msgbox DesertRuins_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_DESERT_RUINS_RACE
	releaseall
	end

DesertRuins_Text_NovaCompetitiveOnly:
	.string "Desert Ruins multi-level temple interiors, surrounding dune patterns, oasis approaches, and residual site at lowest levels.\n"
	.string "Race the ruins. No guidance.$"
```
Locked to exact pixel-map Desert Ruins multi-level temple, Sunspire Desert dunes, Mirage Town edge.

### Glacier Pass / Snowcrest Cave — competitive Nova race stubs
```
GlacierSnowcrest_EventScript_IceBridgesChambersRaceV310::
	lockall
	msgbox GlacierSnowcrest_Text_IceBridgesFullChambers, MSGBOX_DEFAULT
	msgbox GlacierSnowcrest_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_GLACIER_SNOWCREST_RACE
	releaseall
	end

GlacierSnowcrest_Text_NovaCompetitiveOnly:
	.string "Glacier Pass ice bridges and snow gradients, Snowcrest Cave full multi-chamber ice formations and depths, Frostpeak foothills approaches.\n"
	.string "Race the ice. No support.$"
```
Locked to exact pixel-map Glacier Pass ice bridges, Snowcrest Cave entrance and depths, Frostpeak multi-peak snow density.

### Islands interiors — competitive Nova race stubs
```
Islands_EventScript_SettlementInteriorsRaceV310::
	lockall
	msgbox Islands_Text_PreciseDockAnglesBuildingClusters, MSGBOX_DEFAULT
	msgbox Islands_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ISLANDS_INTERIORS_RACE
	releaseall
	end

Islands_Text_NovaCompetitiveOnly:
	.string "Tidefall Island and Mistral Isle full settlement interiors with precise dock plank angles, building clusters, and isolated approaches.\n"
	.string "Race the islands. No help.$"
```
Locked to exact pixel-map Tidefall southwest settlement/dock, Mistral Isle isolated southeast dock/hill.

### Additional specialized Gen 1-9 NPC Aces (v31.0)
- Water/Grass Ace on Crystalwood full lake perimeter and Azure full boardwalks (Swampert, Sceptile, Primarina, Lotad line, Vaporeon)
- Dark/Ghost Ace on Duskwood full paths and residual lake center (Umbreon, Gengar, Spiritomb, Mimikyu, Darkrai-inspired)
- Ground/Rock Ace on Desert Ruins multi-level and Sunspire dunes (Garchomp, Tyranitar, Excadrill, Krookodile, Rhyperior)
- Ice/Flying Ace on Glacier Pass ice bridges and Snowcrest full chambers (Articuno-inspired, Weavile, Abomasnow, Glaceon, Noivern)
- Water/Flying Ace on Tidefall/Mistral island settlements (Pelipper, Swanna, Empoleon, Gyarados, Wingull line)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, lake perimeters, boardwalk networks, multi-level ruins, ice bridges, cave depths, island interiors, coastal paths, pond networks, vortex layers, temple stairs, highland paths, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v31.0)
Intensity scaling and companion following extended to Crystalwood Forest full lake perimeter with boardwalk densities, Duskwood full edge paths and lake approaches, Azure Marshes full boardwalk network and wetland densities, Desert Ruins multi-level temple interiors and dune patterns, Glacier Pass ice bridges and Snowcrest Cave full chambers, Tidefall/Mistral island settlement interiors with precise dock angles, and all prior landmarks. Eclipse Arena rematch notes for lake perimeters, boardwalk networks, multi-level ruins, ice bridges, cave depths, island interiors, residual chambers, coastal paths, pond networks, vortex layers, temple stairs, highland paths, and residual sites, with following companions enabled near all refined landmarks including coastal edges, pond perimeters, and route edges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
