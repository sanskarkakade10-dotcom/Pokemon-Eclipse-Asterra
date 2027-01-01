# Full Story Flow — Pokémon Eclipse: Asterra (v82.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v81.0 retained through deeper gym interiors, full island settlement interiors, Route 19 coastal refinements, Emerald Grove pond network, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional Azure Marshes full boardwalk network, Duskwood full paths, Crystalwood full perimeter, Glacier Pass ice bridges, Snowcrest Cave full chambers, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v82.0)

### Residual legendary sites, wetland/forest/mountain interiors — competitive Nova race and chamber stubs
```
Residual_EventScript_WetlandForestMountainV820::
	lockall
	msgbox Residual_Text_WetlandForestMountainDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_WETLAND_FOREST_MOUNTAIN_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Azure Marshes full boardwalk network with wetland densities and path curvatures; Duskwood full edge paths and purple forest densities around the eastern lake; Crystalwood full perimeter path curvatures around the large central lake with northern boardwalk densities and dense tree coverage; Glacier Pass full ice bridges and snow gradients connecting Iceveil to Stormpeak; Snowcrest Cave full multi-chamber ice formations and depths.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV820::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and wetland/forest/mountain landmarks: Azure Marshes full boardwalk network with wetland densities, path curvatures through marshes, and connections to Route 19/Harbor; Duskwood full edge paths around the smaller eastern lake with purple forest densities and Route 18 approaches; Crystalwood full perimeter path curvatures around the large central lake with northern boardwalk densities, dense tree coverage, and highland connections via Route 12/13; Glacier Pass full ice bridges and snow gradients connecting Iceveil Town to Stormpeak City; Snowcrest Cave full multi-chamber ice formations, depths, and entrance details in Frostpeak Mountains; residual chambers at all prior sites.

### Additional specialized Gen 1-9 NPC Aces (v82.0)
- Water/Grass Ace at Azure Marshes boardwalks, Verdant Forest lake, and Crystalwood perimeter (Swampert, Sceptile, Mega Swampert notes, Kyogre stub, Celebi stub)
- Ghost/Dark Ace at Duskwood full paths, Black Eclipse vortex edges, and residual castle approaches (Gengar, Umbreon, Darkrai stub, Giratina stub, Spiritomb)
- Ice/Rock Ace at Glacier Pass ice bridges, Snowcrest Cave chambers, and Frostpeak residual summits (Abomasnow, Tyranitar, Mega Abomasnow notes, Articuno, Rayquaza stub)
- Bug/Flying Ace at Crystalwood dense trees, Emerald Grove ponds, and island approaches (Volcarona, Articuno, Mega Scizor notes, Beedrill, Pelipper)
- Psychic/Fairy Ace at Celestia temple approaches, residual highland chambers, and gym interiors (Gardevoir, Alakazam, Mega Gardevoir notes, Xerneas stub, Mewtwo)
- Electric/Steel Ace near Stormpeak connections, Harbor industrial, and gym approaches (Ampharos, Magnezone, Mega Ampharos notes, Zekrom stub, Metagross)
- Ground/Fire Ace at Sunspire Desert dunes, Desert Ruins lowest floors, and Mirage Town (Groudon stub, Charizard, Mega Charizard notes, Rhyperior, Garchomp)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, wetland boardwalks, forest perimeters, ice bridges, cave depths, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v82.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, Azure Marshes full boardwalk network, Duskwood full paths, Crystalwood full perimeter, Glacier Pass ice bridges, Snowcrest Cave full chambers, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact boardwalk densities, lake perimeter path curvatures, ice bridge styles, cave chamber ice formations, and snow gradients.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
