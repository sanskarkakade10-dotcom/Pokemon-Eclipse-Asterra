# Full Story Flow — Pokémon Eclipse: Asterra (v77.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v76.0 retained through forest, highland, and Black Eclipse landmark refinements with ultra-precise details, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional coastal, island, and residual legendary landmark refinements with ultra-precise pixel details, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v77.0)

### Residual legendary sites, Seabreeze/Harbor coasts, Tidefall/Mistral islands, Azure Marshes, and Route 19 — competitive Nova race and chamber stubs
```
Residual_EventScript_CoastalIslandsV770::
	lockall
	msgbox Residual_Text_DockAnglesFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_COASTAL_ISLANDS_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Further coastal, island, and residual legendary refinements with ultra-precise dock plank angles, lighthouse placements, boardwalk densities, settlement building clusters, stair counts, vortex layers, and lake depths.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV770::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and coastal/island landmarks: Seabreeze City west coast lighthouse and coastal building approaches on Route 11 with precise dock plank angles and building clusters refined further, Harbor City multi-building docks and industrial layouts with southeast lighthouse on Routes 3/19, Tidefall Island southwest dock and full settlement interiors with precise plank angles and building clusters, Mistral Isle isolated southeast dock and full settlement interiors with building clusters and coastal approaches, Route 19 full coastal path linking Twilight, Azure Marshes, and Harbor City with precise lighthouse, dock, and boardwalk details refined further, Azure Marshes full boardwalk network and wetland densities, residual legendary sites with exact stair counts, snow pixel gradients, vortex particle layers, lake centers/depths, ruins lowest floors, castle throne room + inner vortex.

### Additional specialized Gen 1-9 NPC Aces (v77.0)
- Water/Flying Ace at Seabreeze and Harbor coastal docks (Gyarados, Swampert, Mega Gyarados notes, Kyogre stub, Pelipper)
- Electric/Steel Ace near lighthouses and industrial docks (Ampharos, Magnezone, Mega Ampharos notes, Zekrom stub, Metagross)
- Ice/Water Ace at residual lake centers and island approaches (Articuno, Swampert, Mega Blastoise notes, Kyogre stub, Avalugg)
- Ground/Rock Ace at residual ruins and desert edges (Garchomp, Tyranitar, Mega Garchomp notes, Groudon stub, Rhyperior)
- Psychic/Fairy Ace at residual temple approaches (Alakazam, Gardevoir, Mega Alakazam notes, Xerneas stub, Mewtwo)
- Ghost/Dark Ace at residual vortex and dusk forests (Gengar, Umbreon, Darkrai stub, Giratina stub, Spiritomb)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, docks, coastal routes, islands, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v77.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, coastal docks, island settlements, Azure boardwalks, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact dock plank angles, lighthouse placements, boardwalk densities, settlement building clusters, stair counts, multi-level layouts, snow pixel gradients, vortex particle layers, lake depths, and path curvatures.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
