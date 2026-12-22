# Full Story Flow — Pokémon Eclipse: Asterra (v15.1)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v15.0 retained through Tidefall/Mistral, Route 1 bridges, Celestia multi-level, residual refinements.]

## Emerald Grove full pond network, Route 19 coastal refinements, additional Aces, residual site edges (v15.1)

### Emerald Grove — full southern pond network competitive Nova race
```
EmeraldGrove_EventScript_PondNetworkRaceV151::
	lockall
	msgbox EmeraldGrove_Text_Ponds, MSGBOX_DEFAULT
	msgbox EmeraldGrove_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_EMERALD_GROVE_POND_RACE
	releaseall
	end

EmeraldGrove_Text_NovaCompetitiveOnly:
	.string "Emerald Grove full pond network.\n"
	.string "Southern green grove ponds, small bridges, dense tree coverage.\n"
	.string "Race me the ponds. No help. Beat me.$"
```
Locked to Emerald Grove southern pond network, small bridges, and dense tree coverage on the official pixel map.

### Route 19 — full coastal path competitive Nova race
```
Route19_EventScript_CoastalRaceV151::
	lockall
	msgbox Route19_Text_Coastal, MSGBOX_DEFAULT
	msgbox Route19_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE19_COASTAL_RACE
	releaseall
	end

Route19_Text_NovaCompetitiveOnly:
	.string "Route 19 full coastal path.\n"
	.string "Twilight to Azure Marshes to Harbor City with lighthouse, docks, boardwalks.\n"
	.string "Race me the coast. No support. Prove it.$"
```
Locked to Route 19 full coastal path linking Twilight Town, Azure Marshes, and Harbor City with precise lighthouse, dock, and boardwalk details on the official pixel map.

### Additional specialized Gen 1-9 NPC Aces (v15.1)
- Grass Ace near Emerald Grove pond network (Venusaur, Rillaboom, Meowscarada)
- Water Ace near Route 19 coastal boardwalks (Gyarados, Swampert, Dondozo)
- Flying Ace near Harbor City lighthouse approaches (Staraptor, Corviknight, Kilowattrel)
- Psychic Ace near Azure Marshes wetland edges (Alakazam, Gardevoir, Indeedee)
- Bug Ace near Emerald Grove dense trees (Scizor, Volcarona, Lokix)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, islands, Route 19 coast, Emerald Grove ponds, and gym interiors: no guidance or support.

### Residual legendary site edge refinements (v15.1)
- Celebi: Crystalwood lake northern perimeter with refined boardwalk densities.
- Rayquaza: Frostpeak multi-peak snow pixel gradients with Glacier Pass ice bridge edges.
- Darkrai: Duskwood lake center path densities to Twilight full paths.
- Giratina: Black Eclipse outer-to-inner vortex gradient and castle courtyard edges.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Journey-inspired QoL deepening (v15.1)
Intensity scaling and companion following extended to Emerald Grove full pond network, Route 19 full coastal path, Azure Marshes boardwalks, Harbor City docks, and remaining residual site edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including coastal paths, pond bridges, and island docks.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
