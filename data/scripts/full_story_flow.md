# Full Story Flow — Pokémon Eclipse: Asterra (v88.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v87.0 retained through Azure Marshes full boardwalk network, Emerald Grove pond network, Route 19 coastal path, Tidefall/Mistral interiors, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional Crystalwood Forest full lake perimeter and northern boardwalks with dense tree coverage, Duskwood full paths and lake edge with purple forest densities, Desert Ruins multi-level full interiors and surrounding dunes, Glacier Pass full ice bridges and snow gradients, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v88.0)

### Residual legendary sites, forest/desert/mountain landmarks — competitive Nova race and chamber stubs
```
Residual_EventScript_ForestDesertMountainV880::
	lockall
	msgbox Residual_Text_ForestDesertMountainDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_FOREST_DESERT_MOUNTAIN_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Crystalwood Forest full lake perimeter and northern boardwalks with dense tree coverage and path curvatures; Duskwood full paths and lake edge with purple forest densities; Desert Ruins multi-level full interiors and surrounding dune patterns; Glacier Pass full ice bridges and snow pixel gradients; residual interruptions at all prior sites.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV880::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and forest/desert/mountain landmarks: Crystalwood Forest large central lake with full perimeter path curvatures, northern boardwalk densities, dense tree coverage, and highland connections; Duskwood smaller eastern lake with full edge paths and purple forest densities; Desert Ruins multi-level temple full interiors (lowest floors, multi-floor layouts) and surrounding dune patterns in Sunspire Desert; Glacier Pass full ice bridges connecting Iceveil to Stormpeak with snow pixel gradients and distinct peak shapes; residual chambers at all prior sites including Azure Marshes boardwalks, Emerald Grove ponds, Route 19 coastal, islands, Black Eclipse vortex gradients, castle multi-tower, Route 16 approaches, Frostpeak multi-peak, Snowcrest Cave, highland temple.

### Additional specialized Gen 1-9 NPC Aces (v88.0)
- Fairy/Dragon Ace at Crystalwood lake perimeter and northern boardwalks (Gardevoir, Dragonite, Mega Gardevoir notes, Goodra)
- Ghost/Psychic Ace at Duskwood full paths and lake edge (Gengar, Alakazam, Mega Gengar notes, Mismagius)
- Ground/Rock Ace at Desert Ruins multi-level interiors and surrounding dunes (Garchomp, Tyranitar, Mega Garchomp notes, Rhyperior)
- Ice/Flying Ace at Glacier Pass full ice bridges and snow gradients (Weavile, Articuno stub, Mega Abomasnow notes, Delibird)
- Water/Grass Ace at residual forest lake edges and prior wetland sites (Swampert, Venusaur, Mega Swampert notes, Serperior)
- Electric/Steel Ace at residual mountain approaches and prior highlands (Magnezone, Metagross, Mega Metagross notes, Rotom)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, forest lake perimeters, purple forest densities, desert dune patterns, ice bridges, snow gradients, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v88.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, Crystalwood full lake perimeter and northern boardwalks, Duskwood full paths and lake edge, Desert Ruins multi-level interiors and dunes, Glacier Pass full ice bridges and snow gradients, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact boardwalk densities, lake perimeter path curvatures, purple forest densities, dune patterns, ice bridge styles, snow pixel gradients, building clusters, vortex particle density, tower counts, tree density clusters, dock plank angles, and bridge styles.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
