# Full Story Flow — Pokémon Eclipse: Asterra (v56.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v55.0 retained through Tidefall Island and Mistral Isle settlement interiors, dock angles, building clusters, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Azure Marshes full boardwalk network refinements and Emerald Grove pond network details, more specialized Grass/Water/Bug Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v56.0)

### Azure Marshes — competitive Nova race and boardwalk stubs
```
AzureMarshes_EventScript_BoardwalkRaceV560::
	lockall
	msgbox AzureMarshes_Text_BoardwalkApproach, MSGBOX_DEFAULT
	msgbox AzureMarshes_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_AZURE_MARSHES_RACE
	releaseall
	end

AzureMarshes_Text_NovaCompetitiveOnly:
	.string "Azure Marshes full boardwalk network refinements, wetland densities, path curvatures through marshes, residual interruptions at boardwalk edges.\n"
	.string "Race the marshes. No support.$"
```
Locked to exact pixel-map Azure Marshes boardwalk network linking to Route 19 and Emerald Grove approaches, dense wetland coverage, small bridges.

### Emerald Grove — competitive Nova race and pond stubs
```
EmeraldGrove_EventScript_PondNetworkRaceV560::
	lockall
	msgbox EmeraldGrove_Text_PondApproach, MSGBOX_DEFAULT
	msgbox EmeraldGrove_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_EMERALD_GROVE_RACE
	releaseall
	end

EmeraldGrove_Text_NovaCompetitiveOnly:
	.string "Emerald Grove full southern pond network with small bridges, dense tree coverage, path curvatures, residual interruptions at pond edges.\n"
	.string "Race the grove. No support.$"
```
Locked to exact pixel-map Emerald Grove southern ponds, small bridges over water, dense green tree clusters, approaches from Route 6 and Route 7.

### Additional specialized Gen 1-9 NPC Aces (v56.0)
- Grass/Water Ace on Azure Marshes boardwalks (Ludicolo, Decidueye, Swampert, Serperior, Vileplume)
- Bug/Grass Ace in Emerald Grove pond network (Scizor, Heracross, Decidueye, Serperior, Yanmega)
- Water/Bug Ace on marsh boardwalk edges (Pelipper, Yanmega, Gyarados, Scizor, Barraskewda)
- Grass/Bug Ace near Emerald Grove pond bridges (Venusaur, Scizor, Decidueye, Heracross, Ludicolo)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at boardwalk edges, pond networks, and small bridges: no guidance or support.

### Journey-inspired QoL deepening (v56.0)
Intensity scaling and companion following extended to Azure Marshes full boardwalk network and Emerald Grove pond network details, and all prior residual sites. Eclipse Arena rematch notes for marshes boardwalks, grove ponds, and small bridges, with following companions enabled near all refined landmarks including wetland paths and pond edges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
