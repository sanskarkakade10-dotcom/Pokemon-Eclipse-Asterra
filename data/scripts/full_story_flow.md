# Full Story Flow — Pokémon Eclipse: Asterra (v48.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v47.0 retained through Crystalwood Forest large central lake, Route 12 central river bridges to Celestia, Celestia Highlands multi-tier temple, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, etc.]

## Duskwood lake edge paths and purple forest densities, Route 18 approaches to Twilight Town, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v48.0)

### Duskwood / Route 18 / Twilight Town — competitive Nova race and residual stubs
```
Duskwood_EventScript_LakeRaceV480::
	lockall
	msgbox Duskwood_Text_LakePurpleTwilight, MSGBOX_DEFAULT
	msgbox Duskwood_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_DUSKWOOD_RACE
	releaseall
	end

Duskwood_Text_NovaCompetitiveOnly:
	.string "Duskwood purple forest densities with smaller eastern lake and full edge paths, Route 18 approaches to Twilight Town dusk-palette buildings and lighthouse, residual Darkrai interruptions at lake center.\n"
	.string "Race the lake edge and dusk approaches. No support.$"
```
Locked to exact pixel-map Duskwood purple forest and lake, Route 18 paths to Twilight Town (dusk-palette roofs, lighthouse), residual legendary interruptions at lake center and dusk paths.

### Additional specialized Gen 1-9 NPC Aces (v48.0)
- Ghost/Dark Ace on Duskwood lake edge paths and purple forest densities (Gengar, Umbreon, Mimikyu, Houndoom, Darkrai)
- Dark/Fairy Ace on Route 18 approaches and Twilight Town lighthouse edges (Tyranitar, Sylveon, Grimmsnarl, Hydreigon, Yveltal)
- Ghost/Psychic Ace on residual Duskwood lake center and dusk building clusters (Mismagius, Alakazam, Chandelure, Hatterene, Giratina)
- Poison/Dark Ace on Route 18 forest edges and Twilight Town approaches (Crobat, Skuntank, Toxicroak, Dragalge, Eternatus)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual Duskwood lake center, purple forest paths, Route 18 approaches, and legendary chamber sites: no guidance or support.

### Journey-inspired QoL deepening (v48.0)
Intensity scaling and companion following extended to Duskwood purple forest densities and lake edge paths, Route 18 approaches to Twilight Town dusk-palette buildings and lighthouse, residual legendary lake center and dusk paths, and all prior landmarks. Eclipse Arena rematch notes for endgame dusk zones, residual sites, and residual legendary interruptions, with following companions enabled near all refined landmarks including purple tree clusters, lake edge boardwalks, and dusk roof orientations.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
