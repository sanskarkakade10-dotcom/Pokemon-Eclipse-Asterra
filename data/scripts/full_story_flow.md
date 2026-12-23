# Full Story Flow — Pokémon Eclipse: Asterra (v15.6)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v15.5 retained through Route 5 desert edge, Mirage Town clusters, Desert Ruins multi-level interiors, island dock refinements, residual chambers.]

## Route 6/7 Emerald Grove approaches and southern coastal refinements, residual chamber details, additional Aces (v15.6)

### Route 6 — Emerald Grove full approaches competitive Nova race
```
Route6_EventScript_EmeraldApproachesRaceV156::
	lockall
	msgbox Route6_Text_EmeraldApproaches, MSGBOX_DEFAULT
	msgbox Route6_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE6_EMERALD_RACE
	releaseall
	end

Route6_Text_NovaCompetitiveOnly:
	.string "Route 6 Emerald Grove approaches.\n"
	.string "Southern pond network edges, dense trees, small bridges.\n"
	.string "Race me the grove. No help. Beat me.$"
```
Locked to Route 6 Emerald Grove approaches and pond network on the official pixel map.

### Route 7 — southern coastal path with islets competitive Nova race
```
Route7_EventScript_SouthernCoastalRaceV156::
	lockall
	msgbox Route7_Text_SouthernCoastal, MSGBOX_DEFAULT
	msgbox Route7_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE7_COASTAL_RACE
	releaseall
	end

Route7_Text_NovaCompetitiveOnly:
	.string "Route 7 southern coastal path.\n"
	.string "Islets, path curvatures, Emerald Grove connections.\n"
	.string "Race me the coast. No support.$"
```
Locked to Route 7 southern coastal path and islets on the official pixel map.

### Residual legendary chamber refinements (v15.6)
- Celebi: Crystalwood lake depths with refined boardwalk densities.
- Rayquaza: Frostpeak multi-peak summits with exact snow pixel gradients and distinct peak shapes.
- Darkrai: Duskwood lake center and full edge paths with dusk-palette details.
- Giratina: Black Eclipse castle throne room + inner vortex layers with particle density transitions.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v15.6)
- Bug Ace near Emerald Grove pond edges (Scyther, Heracross, Lokix)
- Fairy Ace near Route 7 coastal islets (Clefable, Gardevoir, Tinkaton)
- Poison Ace near residual chamber edges (Nidoking, Gengar, Clodsire)
- Grass Ace near Emerald Grove (Venusaur, Sceptile, Meowscarada)
- Water Ace near southern coastal (Blastoise, Empoleon, Quaquaval)
- Flying Ace near coastal approaches (Pidgeot, Staraptor, Corviknight)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, grove approaches, and coastal paths: no guidance or support.

### Journey-inspired QoL deepening (v15.6)
Intensity scaling and companion following extended to Route 6 Emerald Grove approaches, Route 7 southern coastal path with islets, residual legendary full chambers, and remaining route edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including pond networks, coastal islets, and vortex gradients.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
