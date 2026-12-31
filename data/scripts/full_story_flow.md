# Full Story Flow — Pokémon Eclipse: Asterra (v79.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v78.0 retained through northern mountain, desert, and central river landmark refinements with ultra-precise details, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional coastal, forest, and island landmark refinements with ultra-precise pixel details, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v79.0)

### Residual legendary sites, Seabreeze/Aurora/Harbor/Twilight, forests, Azure/Emerald, islands — competitive Nova race and chamber stubs
```
Residual_EventScript_CoastalForestIslandV790::
	lockall
	msgbox Residual_Text_CoastalForestIslandDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_COASTAL_FOREST_ISLAND_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Further coastal, forest, and island refinements with ultra-precise lighthouse placements, dock plank angles, warm roof clusters, dusk-palette orientations, forest lake shapes and tree densities, boardwalk plank styles, pond bridges, island settlement interiors.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV790::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and coastal/forest/island landmarks: Seabreeze City lighthouse and coastal building approaches with dock plank angles, Aurora City forest-adjacent warm roof paths and building clusters, Harbor City multi-building docks and industrial layouts with lighthouse, Twilight Town dusk-palette building orientations and lighthouse, Verdant Forest lake and dense tree pixel clusters, Crystalwood Forest large lake perimeter and northern approaches, Azure Marshes full boardwalk network with plank styles, Emerald Grove southern ponds with small bridges and path curvatures, Tidefall Island and Mistral Isle settlement interiors with precise dock angles and building clusters, Routes 11/14/3/19/7 coastal paths with islets.

### Additional specialized Gen 1-9 NPC Aces (v79.0)
- Water/Flying Ace at Seabreeze lighthouse, Harbor docks, and coastal routes (Swampert, Pelipper, Mega Swampert notes, Kyogre stub, Skarmory)
- Grass/Bug Ace at Verdant Forest lake, Emerald Grove ponds, and Crystalwood perimeter (Sceptile, Scizor, Mega Sceptile notes, Celebi stub, Volcarona)
- Electric/Steel Ace near Harbor industrial and Stormpeak connections (Ampharos, Magnezone, Mega Ampharos notes, Zekrom stub, Metagross)
- Fairy/Psychic Ace at Aurora warm roofs and residual highland approaches (Gardevoir, Alakazam, Mega Gardevoir notes, Xerneas stub, Mewtwo)
- Ghost/Dark Ace at Twilight dusk-palette and residual vortex edges (Gengar, Umbreon, Darkrai stub, Giratina stub, Spiritomb)
- Rock/Ground Ace near island approaches and desert-coast edges (Tyranitar, Garchomp, Mega Tyranitar notes, Groudon stub, Rhyperior)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, coastal approaches, forest lakes, island docks, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v79.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, coastal cities and lighthouses, forest lakes and boardwalks, island settlements, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact dock plank angles, roof color clusters, tree density pixel clusters, boardwalk plank styles, pond bridge positions, island dock orientations, lighthouse placements, and lake shapes.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
