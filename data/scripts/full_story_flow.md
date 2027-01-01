# Full Story Flow — Pokémon Eclipse: Asterra (v81.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v80.0 retained through further northern residual peaks, desert ruins interiors, central river conduit details, Black Eclipse vortex gradients, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional deeper gym interiors, full island settlement interiors, Route 19 coastal refinements, Emerald Grove pond network, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v81.0)

### Residual legendary sites, gym interiors, islands, coastal, Emerald Grove — competitive Nova race and chamber stubs
```
Residual_EventScript_GymIslandsCoastalGroveV810::
	lockall
	msgbox Residual_Text_GymIslandsCoastalGroveDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_GYM_ISLANDS_COASTAL_GROVE_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Deeper gym interiors locked to building exteriors with precise roof colors, dock/lighthouse approaches, temple stairs, snow homes, dusk-palette, warm roofs; full island settlement interiors with precise dock plank angles and building clusters; Route 19 full coastal path with lighthouse, dock, and boardwalk details; Emerald Grove full pond network with small bridges and dense tree coverage.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV810::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and gym/island/coastal/grove landmarks: all 8 gym interiors (Aurelia blue civic, Maren lighthouse, Solene temple multi-tier stairs, Kael docks industrial, Frost snow-adjacent homes, Vesper mountain clusters, Liora dusk-palette + lighthouse, Helios warm roofs), Tidefall Island and Mistral Isle full settlement interiors with precise dock plank angles and building clusters, Route 19 full coastal path linking Twilight, Azure Marshes, and Harbor City with precise lighthouse, dock, and boardwalk details, Emerald Grove southern ponds with small bridges and path curvatures through dense tree coverage, residual chambers at Celestia temple, Frostpeak summits, Duskwood lake, Crystalwood depths, Desert Ruins lowest levels, Black Eclipse castle throne room + inner vortex.

### Additional specialized Gen 1-9 NPC Aces (v81.0)
- Water/Flying Ace at Route 19 coastal path, Seabreeze/Harbor lighthouses, and island docks (Swampert, Articuno, Mega Swampert notes, Kyogre stub, Pelipper)
- Grass/Bug Ace at Emerald Grove pond network, Verdant Forest lake, and Crystalwood perimeter (Sceptile, Volcarona, Mega Sceptile notes, Celebi stub, Scizor)
- Electric/Steel Ace near Stormpeak connections, Harbor industrial, and gym approaches (Ampharos, Magnezone, Mega Ampharos notes, Zekrom stub, Metagross)
- Fairy/Psychic Ace at Celestia temple approaches, residual highland chambers, and gym interiors (Gardevoir, Alakazam, Mega Gardevoir notes, Xerneas stub, Mewtwo)
- Ghost/Dark Ace at Black Eclipse vortex edges, Duskwood lake, and residual castle approaches (Gengar, Umbreon, Darkrai stub, Giratina stub, Spiritomb)
- Rock/Ground Ace at Sunspire Desert dunes, Desert Ruins lowest floors, and Mirage Town (Groudon stub, Tyranitar, Mega Tyranitar notes, Rhyperior, Garchomp)
- Ice/Flying Ace at Frostpeak residual summits, Snowcrest Cave depths, and Glacier Pass (Abomasnow, Articuno, Mega Abomasnow notes, Rayquaza stub, Delibird)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, gym interiors, island docks, coastal paths, forest ponds, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v81.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, deeper gym interiors, full island settlement interiors, Route 19 coastal path, Emerald Grove pond network, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact roof colors, dock plank angles, boardwalk densities, pond bridge styles, temple stair counts, and snow gradients.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
