# Full Story Flow — Pokémon Eclipse: Asterra (v15.3)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v15.2 retained through Verdant Forest lake, Crystalwood/Duskwood lakes, Desert Ruins, Glacier/Snowcrest, residual chambers.]

## Seabreeze lighthouse/coast, Aurora forests, Azure Marshes, Route 2 river fork, coastal islets, gym interiors, residual edges, additional Aces (v15.3)

### Seabreeze City — lighthouse and coastal approaches competitive Nova race
```
Seabreeze_EventScript_LighthouseCoastRaceV153::
	lockall
	msgbox Seabreeze_Text_Lighthouse, MSGBOX_DEFAULT
	msgbox Seabreeze_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SEABREEZE_LIGHTHOUSE_RACE
	releaseall
	end

Seabreeze_Text_NovaCompetitiveOnly:
	.string "Seabreeze City lighthouse.\n"
	.string "Coastal approaches, Route 11 path.\n"
	.string "Race me the coast. No help. Beat me.$"
```
Locked to Seabreeze City west coast lighthouse and Route 11 coastal approaches on the official pixel map.

### Aurora City — surrounding forests and Route 14 competitive Nova race
```
Aurora_EventScript_ForestsRoute14RaceV153::
	lockall
	msgbox Aurora_Text_Forests, MSGBOX_DEFAULT
	msgbox Aurora_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_AURORA_FORESTS_RACE
	releaseall
	end

Aurora_Text_NovaCompetitiveOnly:
	.string "Aurora City west coast forests.\n"
	.string "Route 14 path through trees, warm roofs.\n"
	.string "Race me the forests. No support.$"
```
Locked to Aurora City surrounding forests and Route 14 west coast paths on the official pixel map.

### Azure Marshes — full boardwalk network refinements competitive Nova race
```
AzureMarshes_EventScript_BoardwalksRaceV153::
	lockall
	msgbox AzureMarshes_Text_Boardwalks, MSGBOX_DEFAULT
	msgbox AzureMarshes_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_AZURE_BOARDWALKS_RACE
	releaseall
	end

AzureMarshes_Text_NovaCompetitiveOnly:
	.string "Azure Marshes full boardwalk network.\n"
	.string "Wetland densities, Route 19 coastal edge.\n"
	.string "Race me the marshes. No guidance.$"
```
Locked to Azure Marshes full boardwalk network and wetland densities on the official pixel map.

### Route 2 — river fork east of Eclipse Haven competitive Nova race
```
Route2_EventScript_RiverForkRaceV153::
	lockall
	msgbox Route2_Text_Fork, MSGBOX_DEFAULT
	msgbox Route2_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE2_FORK_RACE
	releaseall
	end

Route2_Text_NovaCompetitiveOnly:
	.string "Route 2 river fork.\n"
	.string "East of Eclipse Haven, central river split.\n"
	.string "Race me the fork. No help.$"
```
Locked to Route 2 river fork east of Eclipse Haven on the official pixel map.

### Small coastal islets near Route 7 and Route 3 competitive Nova race
```
Islets_EventScript_CoastalRaceV153::
	lockall
	msgbox Islets_Text_Coast, MSGBOX_DEFAULT
	msgbox Islets_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ISLETS_RACE
	releaseall
	end

Islets_Text_NovaCompetitiveOnly:
	.string "Small coastal islets.\n"
	.string "Near Route 7 and Route 3, dock approaches.\n"
	.string "Race me the islets. No support.$"
```
Locked to small coastal islets near Route 7 and Route 3 on the official pixel map.

### Gym interiors refinements (v15.3)
All 8 gym interiors locked to exteriors: Aurelia civic building in Eclipse Haven, Maren lighthouse-adjacent in Seabreeze, Solene multi-tier temple in Celestia, Kael industrial docks in Harbor, Frost snow homes in Iceveil, Vesper mountain clusters in Stormpeak, Liora dusk-palette + lighthouse in Twilight, Helios warm roofs in Aurora. Competitive Nova races inside each: no guidance or support.

### Additional specialized Gen 1-9 NPC Aces (v15.3)
- Flying Ace near Seabreeze lighthouse/Route 11 (Pidgeot, Staraptor, Corviknight)
- Fire Ace near Aurora forests/Route 14 (Charizard, Blaziken, Skeledirge)
- Water Ace near Azure Marshes boardwalks (Gyarados, Swampert, Dondozo)
- Electric Ace near Route 2 river fork (Raichu, Luxray, Miraidon)
- Normal Ace near small coastal islets (Snorlax, Slaking, Ursaluna)
- Bug Ace near forest edges (Scizor, Volcarona, Lokix)
- Fairy Ace near residual edges (Gardevoir, Tinkaton, Flutter Mane)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual edges, coasts, forests, and gym interiors: no guidance or support.

### Residual legendary edge refinements (v15.3)
- Celebi: Crystalwood lake edges and Verdant boardwalk approaches.
- Rayquaza: Frostpeak foothills and Glacier Pass approaches.
- Darkrai: Duskwood lake edge paths to Twilight.
- Giratina: Black Eclipse outer vortex field edges.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Journey-inspired QoL deepening (v15.3)
Intensity scaling and companion following extended to Seabreeze lighthouse/coast, Aurora forests, Azure Marshes boardwalks, Route 2 river fork, small coastal islets, all gym interiors, and residual edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including coastal lighthouses, forest paths, marsh boardwalks, and river forks.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
