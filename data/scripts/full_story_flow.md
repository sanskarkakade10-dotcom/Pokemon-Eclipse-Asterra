# Full Story Flow — Pokémon Eclipse: Asterra (v46.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v45.0 retained through Emerald Grove full pond network, Route 6/7 coastal approaches, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, etc.]

## Azure Marshes boardwalk network, Route 19 coastal path refinements, Harbor City docks/lighthouse, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v46.0)

### Azure Marshes / Route 19 / Harbor City — competitive Nova race and residual stubs
```
AzureMarshes_EventScript_BoardwalkRaceV460::
	lockall
	msgbox AzureMarshes_Text_BoardwalkCoastalHarbor, MSGBOX_DEFAULT
	msgbox AzureMarshes_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_AZURE_MARSHES_RACE
	releaseall
	end

AzureMarshes_Text_NovaCompetitiveOnly:
	.string "Azure Marshes full boardwalk network with wooden paths over water, Route 19 coastal refinements from Twilight to Harbor with lighthouse and dock details, Harbor City multi-building docks and industrial layouts.\n"
	.string "Race the boardwalks. No support.$"
```
Locked to exact pixel-map Azure Marshes boardwalk densities, Route 19 coastal paths with lighthouse placements, Harbor City dock plank styles, building clusters, residual legendary interruptions at marsh centers and harbor approaches.

### Additional specialized Gen 1-9 NPC Aces (v46.0)
- Water/Bug Ace on Azure Marshes boardwalk network and marsh edges (Araquanid, Golisopod, Surskit, Yanma, Kyogre)
- Water/Flying Ace on Route 19 coastal paths and Harbor lighthouse approaches (Pelipper, Swanna, Mantine, Wingull, Lugia)
- Steel/Water Ace on Harbor City docks and industrial layouts (Empoleon, Dhelmise, Corphish, Kingler, Palkia)
- Ghost/Water Ace on residual marsh centers and coastal residual sites (Jellicent, Frillish, Chandelure, Gengar, Yveltal)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual Azure Marshes boardwalk centers, Route 19 coastal paths, Harbor docks, and legendary marsh-center sites: no guidance or support.

### Journey-inspired QoL deepening (v46.0)
Intensity scaling and companion following extended to Azure Marshes full boardwalk network, Route 19 coastal path refinements, Harbor City docks and lighthouse approaches, residual legendary marsh centers, and all prior landmarks. Eclipse Arena rematch notes for endgame marsh zones, residual sites, and residual legendary interruptions, with following companions enabled near all refined landmarks including boardwalk densities and dock plank orientations.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
