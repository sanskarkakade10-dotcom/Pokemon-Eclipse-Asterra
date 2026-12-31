# Full Story Flow — Pokémon Eclipse: Asterra (v80.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v79.0 retained through coastal, forest, and island landmark refinements with ultra-precise details, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional northern residual peaks, desert ruins interiors, central river conduit details, Black Eclipse vortex gradients, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v80.0)

### Residual legendary sites, northern peaks, desert ruins, central river, Black Eclipse — competitive Nova race and chamber stubs
```
Residual_EventScript_NorthernDesertRiverVortexV800::
	lockall
	msgbox Residual_Text_NorthernDesertRiverVortexDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_NORTHERN_DESERT_RIVER_VORTEX_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Further northern residual peaks, desert ruins interiors, central river conduit details, Black Eclipse vortex gradients with ultra-precise snow density variations, distinct peak shapes, dune patterns, multi-level temple lowest floors, wooden/stone bridge plank styles, vortex particle density layers, multi-tower castle courtyard approaches.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV800::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and northern/desert/river/vortex landmarks: Frostpeak Mountains multi-peak snow density variations and distinct peak shapes with residual Rayquaza summits, Snowcrest Cave full multi-chamber ice formations and depths, Glacier Pass ice bridges and snow gradients, Iceveil Town and Stormpeak City building clusters, Sunspire Desert full dune patterns and oasis approaches, Mirage Town desert-edge building clusters, Desert Ruins multi-level temple interiors and surrounding dunes with lowest floors, Route 1 multiple bridges south of Eclipse Haven with wooden and stone plank styles, Route 12 northern bridges approaching Celestia stairs, central river conduit details, Black Eclipse outer-to-inner vortex particle density layers, multi-tower castle courtyard and throne room approaches, Route 16 forest approaches with tree density clusters.

### Additional specialized Gen 1-9 NPC Aces (v80.0)
- Ice/Flying Ace at Frostpeak residual summits, Snowcrest Cave depths, and Glacier Pass (Abomasnow, Articuno, Mega Abomasnow notes, Rayquaza stub, Delibird)
- Ground/Rock Ace at Sunspire Desert dunes, Desert Ruins lowest floors, and Mirage Town (Groudon stub, Tyranitar, Mega Tyranitar notes, Rhyperior, Garchomp)
- Water/Grass Ace at central river bridges (Route 1/12), Emerald Grove, and Verdant Forest (Swampert, Sceptile, Mega Swampert notes, Kyogre stub, Celebi stub)
- Psychic/Fairy Ace at Celestia temple approaches and residual highland chambers (Gardevoir, Alakazam, Mega Gardevoir notes, Xerneas stub, Mewtwo)
- Ghost/Dark Ace at Black Eclipse vortex edges and residual castle approaches (Gengar, Umbreon, Darkrai stub, Giratina stub, Spiritomb)
- Electric/Steel Ace near Stormpeak connections and Harbor industrial (Ampharos, Magnezone, Mega Ampharos notes, Zekrom stub, Metagross)
- Dragon/Bug Ace at residual peaks and forest perimeters (Dragonite, Volcarona, Mega Charizard notes, Rayquaza stub, Scizor)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, peaks, dunes, river bridges, vortex edges, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v80.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, northern residual peaks, desert ruins interiors, central river conduit, Black Eclipse vortex gradients, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact snow density variations, dune patterns, bridge plank styles, vortex particle density layers, multi-tower castle approaches, temple stair counts, and lake shapes.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
