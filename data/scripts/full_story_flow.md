# Full Story Flow — Pokémon Eclipse: Asterra (v58.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v57.0 retained through Frostpeak Mountains multi-peak snow density variations, Snowcrest Cave full multi-chamber ice formations, Glacier Pass ice bridges, Stormpeak City building clusters, more specialized Ice/Electric/Flying Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Duskwood purple forest densities and lake edge paths, Crystalwood large central lake perimeter and boardwalk densities, Twilight Town dusk-palette building orientations and lighthouse, Route 18 full paths, more specialized Ghost/Dark/Fairy Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v58.0)

### Duskwood — competitive Nova race and purple density stubs
```
Duskwood_EventScript_PurpleDensityRaceV580::
	lockall
	msgbox Duskwood_Text_DensityApproach, MSGBOX_DEFAULT
	msgbox Duskwood_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_DUSKWOOD_RACE
	releaseall
	end

Duskwood_Text_NovaCompetitiveOnly:
	.string "Duskwood purple forest densities and lake edge paths, residual Darkrai interruptions at lake edges.\n"
	.string "Race the woods. No support.$"
```
Locked to exact pixel-map Duskwood eastern purple forests with lake and edge paths leading to Twilight Town.

### Crystalwood Forest — competitive Nova race and lake perimeter stubs
```
CrystalwoodForest_EventScript_LakePerimeterRaceV580::
	lockall
	msgbox CrystalwoodForest_Text_LakeApproach, MSGBOX_DEFAULT
	msgbox CrystalwoodForest_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_CRYSTALWOOD_RACE
	releaseall
	end

CrystalwoodForest_Text_NovaCompetitiveOnly:
	.string "Crystalwood large central lake perimeter and boardwalk densities, residual interruptions along the lake.\n"
	.string "Race the forest. No support.$"
```
Locked to exact pixel-map Crystalwood Forest with large central lake, northern perimeter, and boardwalks.

### Twilight Town — competitive Nova race and dusk building stubs
```
TwilightTown_EventScript_DuskBuildingRaceV580::
	lockall
	msgbox TwilightTown_Text_BuildingApproach, MSGBOX_DEFAULT
	msgbox TwilightTown_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TWILIGHT_RACE
	releaseall
	end

TwilightTown_Text_NovaCompetitiveOnly:
	.string "Twilight Town dusk-palette building orientations and lighthouse, residual interruptions near dusk buildings.\n"
	.string "Race the town. No support.$"
```
Locked to exact pixel-map Twilight Town east coast with purple/pink roofs, lighthouse, and dusk palette.

### Route 18 — competitive Nova race and full path stubs
```
Route18_EventScript_FullPathRaceV580::
	lockall
	msgbox Route18_Text_PathApproach, MSGBOX_DEFAULT
	msgbox Route18_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE18_RACE
	releaseall
	end

Route18_Text_NovaCompetitiveOnly:
	.string "Route 18 full paths from Duskwood to Twilight Town, residual interruptions along the route.\n"
	.string "Race the route. No support.$"
```
Locked to exact pixel-map Route 18 connecting Duskwood forests to Twilight Town.

### Additional specialized Gen 1-9 NPC Aces (v58.0)
- Ghost/Dark Ace in Duskwood purple densities (Gengar, Umbreon, Spiritomb, Darkrai, Mimikyu)
- Dark/Ghost Ace near Crystalwood lake perimeter (Umbreon, Gengar, Hydreigon, Dragapult, Tyranitar)
- Fairy/Ghost Ace on Twilight Town dusk approaches (Gardevoir, Mimikyu, Sylveon, Aegislash, Togekiss)
- Dark/Fairy Ace on Route 18 paths (Umbreon, Sylveon, Absol, Grimmsnarl, Togekiss)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at lake edges, forest densities, dusk buildings, and route paths: no guidance or support.

### Journey-inspired QoL deepening (v58.0)
Intensity scaling and companion following extended to Duskwood purple forest densities, Crystalwood large lake perimeter, Twilight Town dusk-palette buildings, Route 18 full paths, and all prior residual sites. Eclipse Arena rematch notes for forests, lakes, towns, and routes, with following companions enabled near all refined landmarks including purple densities and lake boardwalks.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
