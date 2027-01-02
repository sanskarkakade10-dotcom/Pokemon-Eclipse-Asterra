# Full Story Flow — Pokémon Eclipse: Asterra (v90.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v89.0 retained through Snowcrest Cave full multi-chamber ice formations and depths, Frostpeak Mountains multi-peak residual summits with snow pixel gradients and distinct peak shapes, Black Eclipse Zone inner vortex particle layers and multi-tower castle approaches/throne room, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional Tidefall Island and Mistral Isle full settlement interiors with precise dock angles and building clusters, Route 5/7 coastal paths, Emerald Grove full pond network refinements, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v90.0)

### Residual legendary sites, island/coastal/grove landmarks — competitive Nova race and chamber stubs
```
Residual_EventScript_IslandCoastalGroveV900::
	lockall
	msgbox Residual_Text_IslandCoastalGroveDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ISLAND_COASTAL_GROVE_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Tidefall Island and Mistral Isle full settlement interiors with precise dock plank angles and building clusters; Route 5 southern coastal desert edge and Route 7 southern coastal path with islets; Emerald Grove full pond network with small bridges and dense tree coverage; residual interruptions at all prior sites.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV900::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and island/coastal/grove landmarks: Tidefall Island southwest full settlement interiors (precise dock plank angles, building clusters, coastal paths); Mistral Isle southeast isolated full settlement interiors (building clusters, dock orientations); Route 5 southern coastal desert edge approaches; Route 7 southern coastal path with islets and path curvatures; Emerald Grove full pond network (southern green grove ponds, small bridges, dense tree coverage, path curvatures); residual chambers at all prior sites including Snowcrest Cave chambers, Frostpeak summits, Black Eclipse vortex/castle, Crystalwood lake, Duskwood paths, Desert Ruins, Glacier Pass, Azure Marshes, Route 19, highland temple.

### Additional specialized Gen 1-9 NPC Aces (v90.0)
- Water/Grass Ace at Tidefall/Mistral island settlement interiors and coastal docks (Blastoise, Venusaur, Mega Blastoise notes, Swampert)
- Ground/Rock Ace at Route 5/7 coastal paths and desert edges (Garchomp, Tyranitar, Mega Garchomp notes, Rhyperior)
- Grass/Bug Ace at Emerald Grove full pond network and dense tree coverage (Venusaur, Scizor, Mega Venusaur notes, Heracross)
- Flying/Water Ace at island docks and coastal islets (Gyarados, Pidgeot, Mega Gyarados notes, Pelipper)
- Psychic/Fairy Ace at residual island interiors and prior coastal sites (Alakazam, Gardevoir, Mega Alakazam notes, Togekiss)
- Electric/Steel Ace at residual grove edges and prior approaches (Magnezone, Metagross, Mega Metagross notes, Rotom)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, island settlements, coastal paths, grove ponds, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v90.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, Tidefall/Mistral island full settlement interiors, Route 5/7 coastal paths, Emerald Grove full pond network, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact dock plank angles, building clusters, pond bridge styles, tree density clusters, coastal path curvatures, islet positions, snow pixel gradients, vortex particle density, and temple stair counts.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
