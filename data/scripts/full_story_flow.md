# Full Story Flow — Pokémon Eclipse: Asterra (v16.8)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v16.7 retained through Emerald Grove full pond network, Route 6/7 coastal approaches, Grass/Water/Bug Aces, residual refinements.]

## Tidefall/Mistral island settlement interiors, Route 5 coastal desert edges, more Aces, residual refinements (v16.8)

### Tidefall Island — southwest dock and full settlement interiors competitive Nova race
```
Tidefall_EventScript_SettlementRaceV168::
	lockall
	msgbox Tidefall_Text_Settlement, MSGBOX_DEFAULT
	msgbox Tidefall_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDFALL_SETTLEMENT_RACE
	releaseall
	end

Tidefall_Text_NovaCompetitiveOnly:
	.string "Tidefall Island southwest dock and full settlement interiors.\n"
	.string "Precise plank angles, building clusters, coastal approaches.\n"
	.string "Race me the island. No help. Beat me.$"
```
Locked to Tidefall Island dock and settlement on the official pixel map.

### Mistral Isle — isolated southeast dock and full settlement interiors competitive Nova race
```
Mistral_EventScript_SettlementRaceV168::
	lockall
	msgbox Mistral_Text_Settlement, MSGBOX_DEFAULT
	msgbox Mistral_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_MISTRAL_SETTLEMENT_RACE
	releaseall
	end

Mistral_Text_NovaCompetitiveOnly:
	.string "Mistral Isle isolated southeast dock and settlement interiors.\n"
	.string "Building clusters, dock orientations, coastal islets.\n"
	.string "Race me the isle. No support.$"
```
Locked to Mistral Isle dock and settlement on the official pixel map.

### Route 5 — southern coastal desert edge near Mirage Town competitive Nova race
```
Route5_EventScript_DesertEdgeRaceV168::
	lockall
	msgbox Route5_Text_DesertEdge, MSGBOX_DEFAULT
	msgbox Route5_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE5_DESERT_RACE
	releaseall
	end

Route5_Text_NovaCompetitiveOnly:
	.string "Route 5 southern coastal desert edge near Mirage Town.\n"
	.string "Dune patterns, coastal path curvatures, Desert Ruins approaches.\n"
	.string "Race me the edge. No guidance.$"
```
Locked to Route 5 coastal desert edge on the official pixel map.

### Residual legendary chamber refinements (v16.8)
- Celebi: Crystalwood lake depths with refined boardwalk densities and island links.
- Rayquaza: Frostpeak multi-peak summits with exact snow pixel gradients.
- Darkrai: Duskwood lake center with dusk-palette path orientations.
- Giratina: Black Eclipse castle throne room + inner vortex particle density layers.
Competitive Nova interruptions at exact refined landmarks including island docks: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v16.8)
- Flying Ace near Tidefall/Mistral island docks (Pidgeot, Staraptor, Corviknight)
- Ground Ace near Route 5 desert edge / Sunspire (Garchomp, Excadrill, Great Tusk)
- Fairy Ace near Mistral settlement / coastal islets (Gardevoir, Tinkaton, Flutter Mane)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, island settlements, desert edges, and remaining coastal routes: no guidance or support.

### Journey-inspired QoL deepening (v16.8)
Intensity scaling and companion following extended to Tidefall/Mistral full settlement interiors with precise dock angles, Route 5 coastal desert edges, residual legendary full chambers with refined stair counts / snow gradients / vortex layers / lake centers, and remaining island/coastal edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including island docks, dune patterns, and vortex outer fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
