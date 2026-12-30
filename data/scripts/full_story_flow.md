# Full Story Flow — Pokémon Eclipse: Asterra (v64.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v63.0 retained through Crystalwood Forest full lake perimeter with path curvatures and tree densities, Route 8/10/13 northern and highland approaches, more specialized Grass/Psychic/Fairy Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Duskwood full paths and lake edges, Route 16/18 Black Eclipse and Twilight approaches, more specialized Dark/Ghost/Poison Gen 1-9 NPCs, residual interruptions (esp. Darkrai), Journey QoL deepening (v64.0)

### Duskwood — competitive Nova race and lake edge stubs
```
Duskwood_EventScript_LakeEdgeRaceV640::
	lockall
	msgbox Duskwood_Text_LakeApproach, MSGBOX_DEFAULT
	msgbox Duskwood_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_DUSKWOOD_RACE
	releaseall
	end

Duskwood_Text_NovaCompetitiveOnly:
	.string "Duskwood full paths and lake edges with purple forest densities, residual interruptions at lake center and forest depths.\n"
	.string "Race the dusk. No support.$"
```
Locked to exact pixel-map Duskwood with eastern lake, full edge paths, purple tree densities, and connections to Twilight Town.

### Route 16 and Route 18 — competitive Nova race and approach stubs
```
Route16_EventScript_VortexApproachRaceV640::
	lockall
	msgbox Route16_Text_ForestApproach, MSGBOX_DEFAULT
	msgbox Route16_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE16_RACE
	releaseall
	end

Route16_Text_NovaCompetitiveOnly:
	.string "Route 16 Black Eclipse approach forests and vortex edge with tree density clusters and path curvatures, residual interruptions.\n"
	.string "Race the approach. No support.$"

Route18_EventScript_TwilightApproachRaceV640::
	lockall
	msgbox Route18_Text_DuskwoodPath, MSGBOX_DEFAULT
	msgbox Route18_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE18_RACE
	releaseall
	end

Route18_Text_NovaCompetitiveOnly:
	.string "Route 18 full paths from Duskwood to Twilight dusk-palette buildings and lighthouse, residual interruptions.\n"
	.string "Race the path. No support.$"
```
Locked to exact pixel-map Route 16 forest approaches to Black Eclipse outer vortex, Route 18 paths to Twilight Town.

### Additional specialized Gen 1-9 NPC Aces (v64.0)
- Dark/Ghost Ace on Duskwood lake edges (Gastly, Gengar, Umbreon, Spiritomb, Darkrai)
- Ghost/Poison Ace near Route 16 vortex approaches (Haunter, Crobat, Mismagius, Dragapult, Giratina)
- Poison/Dark Ace on Route 18 paths (Ekans, Arbok, Toxicroak, Skuntank, Overqwil)
- Dark/Fairy Ace near Twilight Town lighthouse (Murkrow, Absol, Grimmsnarl, Flutter Mane, Pecharunt)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at lake edges, forest densities, vortex approaches, and dusk buildings: no guidance or support.

### Journey-inspired QoL deepening (v64.0)
Intensity scaling and companion following extended to Duskwood full paths and lake edges, Route 16/18 approaches, Twilight Town, and all prior residual sites. Eclipse Arena rematch notes for the dusk forests and vortex edges, with following companions enabled near all refined landmarks including precise purple densities, path curvatures, and lake edges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
