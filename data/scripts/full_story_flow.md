# Full Story Flow — Pokémon Eclipse: Asterra (v14.8)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v14.7 retained through Black Eclipse vortex/castle, Emerald ponds, Route 19 coastal, island interiors, more Aces.]

## Verdant Forest central lake, Route 8/9/10 edges, deeper gym interiors, more specialized Aces (v14.8)

### Verdant Forest — central lake boardwalks competitive Nova race
```
VerdantForest_EventScript_LakeRaceV148::
	lockall
	msgbox VerdantForest_Text_Lake, MSGBOX_DEFAULT
	msgbox VerdantForest_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_VERDANT_LAKE_RACE
	releaseall
	end

VerdantForest_Text_NovaCompetitiveOnly:
	.string "Verdant Forest central lake.\n"
	.string "Boardwalks through thick trees and path densities.\n"
	.string "Race me around the lake. No help. Beat me.$"
```
Locked to Verdant Forest dense west-central forest with small central lake, boardwalks, and tree clusters on the official pixel map.

### Route 8 / Route 9 / Route 10 — forest and marsh edge competitive Nova races
```
Route8_EventScript_EdgeRaceV148::
	lockall
	msgbox Route8_Text_Edge, MSGBOX_DEFAULT
	msgbox Route8_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE8_EDGE_RACE
	releaseall
	end

Route8_Text_NovaCompetitiveOnly:
	.string "Route 8 Crystalwood southern / highlands approach.\n"
	.string "Path curvatures and tree densities.\n"
	.string "Race me the edge. No support. Prove it.$"
```
```
Route9_EventScript_MarshEdgeRaceV148::
	lockall
	msgbox Route9_Text_Marsh, MSGBOX_DEFAULT
	msgbox Route9_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE9_MARSH_RACE
	releaseall
	end

Route9_Text_NovaCompetitiveOnly:
	.string "Route 9 Azure Marshes edge.\n"
	.string "Boardwalk transitions and wetland densities.\n"
	.string "Race me the edge. No help. Beat me.$"
```
```
Route10_EventScript_NorthernRaceV148::
	lockall
	msgbox Route10_Text_Northern, MSGBOX_DEFAULT
	msgbox Route10_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE10_NORTHERN_RACE
	releaseall
	end

Route10_Text_NovaCompetitiveOnly:
	.string "Route 10 Crystalwood northern perimeter.\n"
	.string "Lake edge paths and tree clusters.\n"
	.string "Race me the perimeter. No support. Prove it.$"
```
Locked to Route 8 (Crystalwood southern / highlands approach), Route 9 (Azure Marshes edge), and Route 10 (Crystalwood northern) path curvatures, densities, and transitions on the official pixel map.

### Deeper gym interior competitive Nova races (all 8)
Competitive Nova races refined inside all 8 gym interiors locked to building exteriors:
- Aurelia (Water / Eclipse Haven blue civic)
- Maren (Flying / Seabreeze lighthouse)
- Solene (Psychic / Celestia temple)
- Kael (Steel / Harbor docks)
- Frost (Ice / Iceveil snow homes)
- Vesper (Electric / Stormpeak roofs)
- Liora (Dark / Twilight purple + lighthouse)
- Helios (Fire / Aurora warm roofs)
No support or healing. Strictly competitive.

### Additional specialized Gen 1-9 NPC Aces
- Bug Ace near Verdant Forest lake boardwalks (Scizor, Volcarona, Lokix)
- Flying Ace near Seabreeze lighthouse approaches (Staraptor, Corviknight, Kilowattrel)
- Ground Ace near Sunspire Desert dune edges (Garchomp, Great Tusk, Clodsire)
- Steel Ace near Harbor industrial docks (Metagross, Tinkaton, Archaludon)
- Normal Ace near Aster Haven river bridges (Snorlax, Ursaluna, Furret)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, Verdant lake, Route 8/9/10 edges, gym interiors: no guidance or support.

### Residual legendary site refinements
- Celebi: Crystalwood lake depths and northern perimeter boardwalk densities.
- Rayquaza: Frostpeak multi-peak snow pixel gradients and distinct peak shapes.
- Darkrai: Duskwood lake center path densities and full edge paths.
- Giratina: Black Eclipse inner vortex particle layers and castle throne room details.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Journey-inspired QoL deepening
Intensity scaling and companion following extended to Verdant Forest central lake boardwalks, Route 8/9/10 forest/marsh edges, and all 8 gym interiors. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including lakes, edges, and interiors.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
