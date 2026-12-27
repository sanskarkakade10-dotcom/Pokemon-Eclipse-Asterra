# Full Story Flow — Pokémon Eclipse: Asterra (v35.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v34.0 retained through Azure Marshes full boardwalk network, Emerald Grove full pond network, Crystalwood/Duskwood lake perimeters, more specialized Gen 1-9 NPCs, etc.]

## Verdant Forest full lake boardwalks, Seabreeze/Harbor coastal refinements, more specialized Gen 1-9 NPCs, Journey QoL deepening (v35.0)

### Verdant Forest / Route 1-2 approaches — competitive Nova race stubs
```
Forest_EventScript_FullLakeBoardwalkRaceV350::
	lockall
	msgbox Forest_Text_FullLakeBoardwalks, MSGBOX_DEFAULT
	msgbox Forest_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_VERDANT_FOREST_RACE
	releaseall
	end

Forest_Text_NovaCompetitiveOnly:
	.string "Verdant Forest central lake full boardwalks through thick trees, Route 1/2 river approaches with multiple bridges.\n"
	.string "Race the forest lake. No support.$"
```
Locked to exact pixel-map Verdant Forest lake and early route bridges.

### Seabreeze City / Harbor City coastal — competitive Nova race stubs
```
Coast_EventScript_LighthouseDockRaceV350::
	lockall
	msgbox Coast_Text_FullLighthouseDocks, MSGBOX_DEFAULT
	msgbox Coast_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SEABREEZE_RACE
	releaseall
	end

Coast_Text_NovaCompetitiveOnly:
	.string "Seabreeze City west coast lighthouse and coastal building approaches, Harbor City multi-building docks and industrial layouts with Route 3/19 details.\n"
	.string "Race the coasts. No guidance.$"
```
Locked to exact pixel-map Seabreeze lighthouse and Harbor docks.

### Additional specialized Gen 1-9 NPC Aces (v35.0)
- Grass/Bug Ace on Verdant Forest full lake boardwalks (Venusaur, Scizor, Heracross, Butterfree, Leavanny)
- Water/Flying Ace on Seabreeze lighthouse and Harbor docks (Gyarados, Pelipper, Wingull, Milotic, Swanna)
- Normal/Fighting Ace on Route 1/2 approaches and early forest edges (Snorlax, Machamp, Hariyama, Ursaring, Conkeldurr)
- Electric/Steel Ace on coastal industrial and lighthouse paths (Magnezone, Electivire, Aggron, Jolteon, Metagross)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual forest lake boardwalks, coastal lighthouses, dock clusters, and early route bridges: no guidance or support.

### Journey-inspired QoL deepening (v35.0)
Intensity scaling and companion following extended to Verdant Forest full lake boardwalks, Seabreeze City lighthouse and coastal approaches, Harbor City multi-building docks, Route 1/2 river bridges, and all prior landmarks. Eclipse Arena rematch notes for forests, coasts, early routes, residual sites, and residual legendary interruptions, with following companions enabled near all refined landmarks including early-game forest and coastal edges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
