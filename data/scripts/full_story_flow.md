# Full Story Flow — Pokémon Eclipse: Asterra (v16.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v15.9 retained through Route 5/6/7/16/17/18/19 coastal/desert/highland/island refinements, residual chambers.]

## Tidefall/Mistral island settlement interiors, Route 4/8/9/10/12/14 refinements, residual chamber details, additional Aces (v16.0)

### Tidefall Island — settlement interiors competitive Nova race
```
Tidefall_EventScript_SettlementInteriorsRaceV160::
	lockall
	msgbox Tidefall_Text_SettlementInteriors, MSGBOX_DEFAULT
	msgbox Tidefall_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDEFALL_INTERIORS_RACE
	releaseall
	end

Tidefall_Text_NovaCompetitiveOnly:
	.string "Tidefall Island settlement interiors.\n"
	.string "Precise dock plank angles, building clusters, southwest orientation.\n"
	.string "Race me the interiors. No help. Beat me.$"
```
Locked to Tidefall Island full settlement interiors on the official pixel map.

### Mistral Isle — settlement interiors competitive Nova race
```
Mistral_EventScript_SettlementInteriorsRaceV160::
	lockall
	msgbox Mistral_Text_SettlementInteriors, MSGBOX_DEFAULT
	msgbox Mistral_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_MISTRAL_INTERIORS_RACE
	releaseall
	end

Mistral_Text_NovaCompetitiveOnly:
	.string "Mistral Isle settlement interiors.\n"
	.string "Isolated southeast dock, precise plank angles, building clusters.\n"
	.string "Race me the isle. No support.$"
```
Locked to Mistral Isle full settlement interiors on the official pixel map.

### Route 4 — western desert approaches competitive Nova race
```
Route4_EventScript_WesternDesertRaceV160::
	lockall
	msgbox Route4_Text_WesternDesert, MSGBOX_DEFAULT
	msgbox Route4_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE4_DESERT_RACE
	releaseall
	end

Route4_Text_NovaCompetitiveOnly:
	.string "Route 4 western desert approaches.\n"
	.string "Near Mirage Town, Desert Ruins multi-level, dune patterns.\n"
	.string "Race me the dunes. No guidance.$"
```
Locked to Route 4 western desert approaches on the official pixel map.

### Route 8 — Crystalwood southern / highlands approach competitive Nova race
```
Route8_EventScript_CrystalwoodSouthernRaceV160::
	lockall
	msgbox Route8_Text_CrystalwoodSouthern, MSGBOX_DEFAULT
	msgbox Route8_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE8_CRYSTALWOOD_RACE
	releaseall
	end

Route8_Text_NovaCompetitiveOnly:
	.string "Route 8 Crystalwood southern / highlands approach.\n"
	.string "Lake perimeter edges, highland trees, path curvatures.\n"
	.string "Race me the forest. No help.$"
```
Locked to Route 8 Crystalwood southern approaches on the official pixel map.

### Route 9 — Azure Marshes edge competitive Nova race
```
Route9_EventScript_AzureEdgeRaceV160::
	lockall
	msgbox Route9_Text_AzureEdge, MSGBOX_DEFAULT
	msgbox Route9_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE9_AZURE_RACE
	releaseall
	end

Route9_Text_NovaCompetitiveOnly:
	.string "Route 9 Azure Marshes edge.\n"
	.string "Boardwalk network start, wetland densities.\n"
	.string "Race me the marshes. No support.$"
```
Locked to Route 9 Azure Marshes edge on the official pixel map.

### Route 10 — Crystalwood northern competitive Nova race
```
Route10_EventScript_CrystalwoodNorthernRaceV160::
	lockall
	msgbox Route10_Text_CrystalwoodNorthern, MSGBOX_DEFAULT
	msgbox Route10_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE10_CRYSTALWOOD_RACE
	releaseall
	end

Route10_Text_NovaCompetitiveOnly:
	.string "Route 10 Crystalwood northern.\n"
	.string "Large lake perimeter, highland approaches.\n"
	.string "Race me the lake. No guidance.$"
```
Locked to Route 10 Crystalwood northern on the official pixel map.

### Route 12 — central river bridges competitive Nova race
```
Route12_EventScript_RiverBridgesRaceV160::
	lockall
	msgbox Route12_Text_RiverBridges, MSGBOX_DEFAULT
	msgbox Route12_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE12_BRIDGES_RACE
	releaseall
	end

Route12_Text_NovaCompetitiveOnly:
	.string "Route 12 central river bridges.\n"
	.string "Plank styles, positions to Celestia temple stairs.\n"
	.string "Race me the bridges. No help.$"
```
Locked to Route 12 central river bridges on the official pixel map.

### Route 14 — west coast forests near Aurora competitive Nova race
```
Route14_EventScript_WestCoastForestsRaceV160::
	lockall
	msgbox Route14_Text_WestCoastForests, MSGBOX_DEFAULT
	msgbox Route14_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE14_FORESTS_RACE
	releaseall
	end

Route14_Text_NovaCompetitiveOnly:
	.string "Route 14 west coast forests near Aurora.\n"
	.string "Forest-adjacent warm roofs, path curvatures.\n"
	.string "Race me the coast. No support.$"
```
Locked to Route 14 west coast forests near Aurora on the official pixel map.

### Residual legendary chamber refinements (v16.0)
- Celebi: Crystalwood lake depths with refined northern perimeter, boardwalk densities, and highland approaches.
- Rayquaza: Frostpeak multi-peak summits with exact snow pixel gradients, distinct peak shapes, foothill approaches, and ice bridge connections.
- Darkrai: Duskwood lake center and full edge paths with dusk-palette building orientations and Route 18 links.
- Giratina: Black Eclipse castle throne room + inner vortex layers with particle density transitions, outer field gradients, and Route 16 edge approaches.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v16.0)
- Bug Ace near Verdant Forest / Route 1/2 (Scizor, Volcarona, Lokix)
- Fairy Ace near Celestia Highlands / Route 17 (Togekiss, Gardevoir, Flutter Mane)
- Ghost Ace near Duskwood / Route 18 (Gengar, Mimikyu, Polteageist)
- Flying Ace near Seabreeze / Route 11 (Pidgeot, Staraptor, Corviknight)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, Tidefall/Mistral interiors, Route 4/8/9/10/12/14 approaches, desert edges, coastal forests, river bridges, and highland approaches: no guidance or support.

### Journey-inspired QoL deepening (v16.0)
Intensity scaling and companion following extended to Tidefall/Mistral island settlement interiors, Route 4 western desert approaches, Route 8 Crystalwood southern, Route 9 Azure edge, Route 10 Crystalwood northern, Route 12 river bridges, Route 14 west coast forests, residual legendary full chambers, and remaining island/desert/highland route edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including lighthouses, ice bridges, snow gradients, dune patterns, dock angles, and vortex outer fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
