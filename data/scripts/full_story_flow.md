# Full Story Flow — Pokémon Eclipse: Asterra (v60.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v59.0 retained through Black Eclipse Zone outer-to-inner vortex gradient and multi-tower castle approaches, Route 16 forest approaches with tree density clusters, more specialized Dark/Ghost/Dragon Gen 1-9 NPCs, residual Giratina interruptions, Journey QoL deepening, etc.]

## Tidefall Island and Mistral Isle full settlement interiors with precise dock plank angles and building clusters, Route 5 southern coastal desert edge, more specialized Water/Flying/Grass Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v60.0)

### Tidefall Island — competitive Nova race and settlement interior stubs
```
TidefallIsland_EventScript_SettlementRaceV600::
	lockall
	msgbox TidefallIsland_Text_SettlementApproach, MSGBOX_DEFAULT
	msgbox TidefallIsland_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDEFALL_RACE
	releaseall
	end

TidefallIsland_Text_NovaCompetitiveOnly:
	.string "Tidefall Island southwest dock and full settlement interiors with precise plank angles and building clusters, residual interruptions at docks.\n"
	.string "Race the island. No support.$"
```
Locked to exact pixel-map Tidefall Island southwest with small settlement, dock, and surrounding waters.

### Mistral Isle — competitive Nova race and settlement interior stubs
```
MistralIsle_EventScript_SettlementRaceV600::
	lockall
	msgbox MistralIsle_Text_SettlementApproach, MSGBOX_DEFAULT
	msgbox MistralIsle_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_MISTRAL_RACE
	releaseall
	end

MistralIsle_Text_NovaCompetitiveOnly:
	.string "Mistral Isle isolated southeast dock and full settlement interiors with building clusters and precise plank angles, residual interruptions at docks and hills.\n"
	.string "Race the isle. No support.$"
```
Locked to exact pixel-map Mistral Isle isolated southeast with dock and small settlement.

### Route 5 — competitive Nova race and coastal desert edge stubs
```
Route5_EventScript_CoastalDesertRaceV600::
	lockall
	msgbox Route5_Text_CoastalDesert, MSGBOX_DEFAULT
	msgbox Route5_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE5_RACE
	releaseall
	end

Route5_Text_NovaCompetitiveOnly:
	.string "Route 5 southern coastal desert edge near Mirage Town with dune patterns, residual interruptions along the path.\n"
	.string "Race the route. No support.$"
```
Locked to exact pixel-map Route 5 connecting Mirage Town to the southern coast with desert edge.

### Additional specialized Gen 1-9 NPC Aces (v60.0)
- Water/Flying Ace on Tidefall Island docks and settlement (Pelipper, Swanna, Mantine, Wingull, Lugia)
- Grass/Water Ace on Mistral Isle interiors and hills (Ludicolo, Kingdra, Ferrothorn, Tangrowth, Kyogre)
- Flying/Water Ace on Route 5 coastal desert edge (Pelipper, Skarmory, Mantine, Altaria, Ho-Oh)
- Water/Grass Ace near island building clusters (Ludicolo, Ferrothorn, Tangrowth, Pelipper, Celebi)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at docks, settlement interiors, coastal edges, and dunes: no guidance or support.

### Journey-inspired QoL deepening (v60.0)
Intensity scaling and companion following extended to Tidefall Island full settlement interiors, Mistral Isle docks and building clusters, Route 5 coastal desert edge, and all prior residual sites. Eclipse Arena rematch notes for the islands, Route 5, and coastal paths, with following companions enabled near all refined landmarks including precise dock plank angles and dune patterns.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
