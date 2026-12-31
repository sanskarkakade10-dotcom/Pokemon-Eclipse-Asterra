# Full Story Flow — Pokémon Eclipse: Asterra (v78.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v77.0 retained through coastal, island, and residual legendary landmark refinements with ultra-precise details, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional northern mountain, desert, and central river landmark refinements with ultra-precise pixel details, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v78.0)

### Residual legendary sites, Frostpeak/Snowcrest/Glacier, Sunspire Desert, Route 12 central river — competitive Nova race and chamber stubs
```
Residual_EventScript_NorthernDesertRiverV780::
	lockall
	msgbox Residual_Text_MountainDesertRiverDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_NORTHERN_DESERT_RIVER_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Further northern mountain, desert, and central river refinements with ultra-precise snow gradients, peak shapes, dune patterns, oasis approaches, multi-level ruins interiors, central river bridge plank styles and positions, and river conduit details.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV780::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and northern/desert/central landmarks: Frostpeak Mountains multi-peak snow density variations and distinct peak shapes with residual Rayquaza summits, Snowcrest Cave full multi-chamber ice formations and depths, Glacier Pass ice bridges and snow gradients, Iceveil Town and Stormpeak City building clusters, Sunspire Desert full dune patterns and oasis approaches, Mirage Town desert-edge building clusters, Desert Ruins multi-level temple interiors and surrounding dunes with lowest floors, Route 12 central river bridges with refined wooden and stone plank styles and positions approaching Celestia stairs, central river conduit details south of Eclipse Haven.

### Additional specialized Gen 1-9 NPC Aces (v78.0)
- Ice/Flying/Rock Ace at Frostpeak summits, Snowcrest Cave, and Glacier Pass (Articuno, Avalugg, Mega Abomasnow notes, Rayquaza stub, Rhyperior)
- Ground/Rock/Fire Ace at Sunspire Desert dunes, Mirage Town, and Desert Ruins (Garchomp, Tyranitar, Mega Garchomp notes, Groudon stub, Heatran)
- Water/Grass Ace at Route 12 central river bridges and river conduit (Swampert, Ludicolo, Mega Swampert notes, Kyogre stub, Roserade)
- Psychic/Fairy Ace at residual temple approaches and highland connections (Alakazam, Gardevoir, Mega Alakazam notes, Xerneas stub, Mewtwo)
- Ghost/Dark Ace at residual vortex edges and dusk approaches (Gengar, Umbreon, Darkrai stub, Giratina stub, Spiritomb)
- Electric/Steel Ace near Stormpeak clusters and residual sites (Ampharos, Magnezone, Mega Ampharos notes, Zekrom stub, Metagross)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, mountain approaches, desert dunes, central river bridges, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v78.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, northern mountain approaches, desert dunes and ruins, central river bridges and conduit, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact snow pixel gradients, peak shapes, dune patterns, oasis approaches, multi-level ruins interiors, bridge plank styles, river conduit, stair counts, vortex layers, and lake depths.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
