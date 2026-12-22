# Full Story Flow — Pokémon Eclipse: Asterra (v14.6)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v14.5 retained through Route 1 bridges, all 8 gym interiors, residual chambers, additional Aces.]

## Crystalwood lake perimeter, Azure Marshes boardwalk network, Glacier Pass ice bridges, remaining edges (v14.6)

### Crystalwood Forest — large lake perimeter competitive Nova race
```
Crystalwood_EventScript_LakePerimeterRaceV146::
	lockall
	msgbox Crystalwood_Text_Lake, MSGBOX_DEFAULT
	msgbox Crystalwood_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_CRYSTALWOOD_LAKE_RACE
	releaseall
	end

Crystalwood_Text_NovaCompetitiveOnly:
	.string "Crystalwood large lake perimeter.\n"
	.string "Path densities and tree clusters from the map.\n"
	.string "Race me around it. No help. Beat me.$"
```
Locked to Crystalwood Forest large central lake and surrounding path curvatures / tree densities on the official pixel map.

### Azure Marshes — full boardwalk network competitive Nova race
```
AzureMarshes_EventScript_BoardwalkRaceV146::
	lockall
	msgbox AzureMarshes_Text_Boardwalks, MSGBOX_DEFAULT
	msgbox AzureMarshes_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_AZURE_BOARDWALK_RACE
	releaseall
	end

AzureMarshes_Text_NovaCompetitiveOnly:
	.string "Azure Marshes full boardwalk network.\n"
	.string "Wooden planks and water densities.\n"
	.string "Race me across them. No support. Prove it.$"
```
Locked to Azure Marshes extensive boardwalk network, water channels, and edge densities on the official pixel map.

### Glacier Pass — ice bridges and snow gradients competitive Nova race
```
GlacierPass_EventScript_IceBridgeRaceV146::
	lockall
	msgbox GlacierPass_Text_IceBridges, MSGBOX_DEFAULT
	msgbox GlacierPass_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_GLACIER_ICE_RACE
	releaseall
	end

GlacierPass_Text_NovaCompetitiveOnly:
	.string "Glacier Pass ice bridges.\n"
	.string "Snow gradients and multi-peak approaches.\n"
	.string "Race me across them. No help. Beat me.$"
```
Locked to Glacier Pass ice bridges, snow density variations, and Frostpeak foothills approaches on the official pixel map.

### Additional specialized Gen 1-9 NPC Aces
- Water Ace near Azure Marshes boardwalks (Swampert, Empoleon, Dondozo)
- Ground Ace near Sunspire Desert dunes (Hippowdon, Clodsire, Great Tusk)
- Ice Ace near Glacier Pass (Abomasnow, Baxcalibur, Chien-Pao)
- Flying Ace near Route 11 lighthouse (Staraptor, Corviknight, Kilowattrel)
- Bug Ace near Emerald Grove ponds (Volcarona, Slither Wing, Lokix)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, Crystalwood lake, Azure boardwalks, Glacier ice bridges, and remaining route edges: no guidance or support.

### Residual legendary site refinements
- Celebi: additional inner chamber stair counts and temple tier details.
- Rayquaza: refined snow pixel gradients on multi-peak summits.
- Darkrai: lake center path densities and boardwalk-adjacent edges.
- Giratina: outer-to-inner vortex particle density transitions.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Journey-inspired QoL deepening
Intensity scaling and companion following extended to Crystalwood lake perimeter, Azure Marshes full boardwalk network, Glacier Pass ice bridges, and residual legendary refinements. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including lakes, boardwalks, and ice bridges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
