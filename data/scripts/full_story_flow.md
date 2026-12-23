# Full Story Flow — Pokémon Eclipse: Asterra (v15.7)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v15.6 retained through Route 6/7 Emerald Grove and southern coastal refinements, residual chambers.]

## Route 8/9/10 Crystalwood/Azure refinements, residual chamber details, additional Aces (v15.7)

### Route 8 — Crystalwood southern / highlands approach competitive Nova race
```
Route8_EventScript_CrystalwoodSouthernRaceV157::
	lockall
	msgbox Route8_Text_CrystalwoodSouthern, MSGBOX_DEFAULT
	msgbox Route8_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE8_CRYSTALWOOD_RACE
	releaseall
	end

Route8_Text_NovaCompetitiveOnly:
	.string "Route 8 Crystalwood southern approach.\n"
	.string "Highlands edge, lake perimeter start, dense trees.\n"
	.string "Race me the approach. No help. Beat me.$"
```
Locked to Route 8 Crystalwood southern / highlands approach on the official pixel map.

### Route 9 — Azure Marshes edge competitive Nova race
```
Route9_EventScript_AzureEdgeRaceV157::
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
Route10_EventScript_CrystalwoodNorthernRaceV157::
	lockall
	msgbox Route10_Text_CrystalwoodNorthern, MSGBOX_DEFAULT
	msgbox Route10_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE10_CRYSTALWOOD_RACE
	releaseall
	end

Route10_Text_NovaCompetitiveOnly:
	.string "Route 10 Crystalwood northern.\n"
	.string "Large lake perimeter, boardwalk densities.\n"
	.string "Race me the forest. No guidance.$"
```
Locked to Route 10 Crystalwood northern lake perimeter on the official pixel map.

### Residual legendary chamber refinements (v15.7)
- Celebi: Crystalwood lake depths with refined boardwalk densities and northern perimeter paths.
- Rayquaza: Frostpeak multi-peak summits with exact snow pixel gradients and distinct peak shapes.
- Darkrai: Duskwood lake center and full edge paths with dusk-palette details.
- Giratina: Black Eclipse castle throne room + inner vortex layers with particle density transitions.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v15.7)
- Psychic Ace near Celestia Highlands approaches (Alakazam, Gardevoir, Espeon)
- Rock Ace near Glacier Pass edges (Golem, Tyranitar, Garganacl)
- Ice Ace near Frostpeak foothills (Cloyster, Mamoswine, Baxcalibur)
- Electric Ace near Stormpeak clusters (Raichu, Luxray, Pawmot)
- Dark Ace near Duskwood paths (Umbreon, Houndoom, Chi-Yu)
- Dragon Ace near residual sites (Dragonite, Salamence, Baxcalibur)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, Crystalwood/Azure approaches, and northern edges: no guidance or support.

### Journey-inspired QoL deepening (v15.7)
Intensity scaling and companion following extended to Route 8 Crystalwood southern approach, Route 9 Azure Marshes edge, Route 10 Crystalwood northern, residual legendary full chambers, and remaining route edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including lake perimeters, boardwalk networks, and vortex gradients.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
