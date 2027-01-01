# Full Story Flow — Pokémon Eclipse: Asterra (v87.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v86.0 retained through Black Eclipse Zone full vortex gradient, castle multi-tower interiors, Route 16 approaches, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional Azure Marshes full boardwalk network with wetland densities, Emerald Grove full pond network with small bridges, Route 19 full coastal path refinements, Tidefall/Mistral island settlement interiors with precise dock angles, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v87.0)

### Residual legendary sites, wetland/grove/coastal/island landmarks — competitive Nova race and chamber stubs
```
Residual_EventScript_WetlandGroveV870::
	lockall
	msgbox Residual_Text_WetlandGroveDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_WETLAND_GROVE_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Azure Marshes full boardwalk network with wetland densities and path curvatures; Emerald Grove full pond network with small bridges and dense tree coverage; Route 19 full coastal path linking Twilight, Azure Marshes, and Harbor City with precise lighthouse, dock, and boardwalk details; Tidefall/Mistral island settlement interiors with precise dock plank angles and building clusters; residual interruptions at all prior sites.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV870::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and wetland/grove/coastal/island landmarks: Azure Marshes extensive boardwalk network through wetland densities with precise path curvatures and small bridges; Emerald Grove southern green grove with full pond network, small bridges, dense tree coverage; Route 19 full coastal path from Twilight Town dusk palette through Azure Marshes boardwalks to Harbor City industrial docks and lighthouse with precise details; Tidefall Island southwest settlement interiors with precise dock plank angles and building clusters; Mistral Isle isolated southeast settlement interiors with building clusters and dock orientations; residual chambers at all prior sites including Black Eclipse vortex gradients, castle multi-tower, Route 16 approaches, Frostpeak multi-peak, Snowcrest Cave, Glacier Pass, desert dunes, forest perimeters, highland temple.

### Additional specialized Gen 1-9 NPC Aces (v87.0)
- Water/Grass Ace at Azure Marshes full boardwalks and Emerald Grove ponds (Swampert, Venusaur, Mega Swampert notes, Serperior, Kyogre stub)
- Flying/Water Ace at Route 19 coastal path, Harbor docks, and island approaches (Pelipper, Gyarados, Mega Gyarados notes, Skarmory)
- Normal/Fairy Ace at Tidefall/Mistral island settlements and dock interiors (Sylveon, Snorlax, Mega Audino notes, Clefable)
- Bug/Grass Ace at Emerald Grove dense trees and Azure wetland edges (Scizor, Amoonguss, Mega Scizor notes, Volcarona)
- Electric/Water Ace at Harbor lighthouse and Route 19 boardwalks (Ampharos, Lanturn, Mega Ampharos notes, Rotom)
- Rock/Ground Ace at residual desert edges and prior coastal islets (Rhyperior, Garchomp, Mega Tyranitar notes, Groudon stub)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, wetland boardwalks, grove ponds, coastal paths, island docks, vortex gradients, castle courtyards, Route 16 approaches, mountain peaks, cave depths, ice bridges, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v87.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, Azure Marshes full boardwalk network, Emerald Grove full pond network, Route 19 full coastal path, Tidefall/Mistral island interiors with precise dock angles, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact boardwalk densities, pond bridge styles, coastal lighthouse placements, dock plank angles, building clusters, vortex particle density, tower counts, tree density clusters, path curvatures, snow pixel gradients, ice formation details, building roof clusters, and bridge styles.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
