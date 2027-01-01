# Full Story Flow — Pokémon Eclipse: Asterra (v83.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v82.0 retained through Azure Marshes boardwalk network, Duskwood full paths, Crystalwood full perimeter, Glacier Pass ice bridges, Snowcrest Cave full chambers, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional Black Eclipse full vortex gradient and castle courtyard, Sunspire Desert full dune patterns and oasis approaches, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v83.0)

### Residual legendary sites, vortex/desert interiors — competitive Nova race and chamber stubs
```
Residual_EventScript_VortexDesertV830::
	lockall
	msgbox Residual_Text_VortexDesertDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_VORTEX_DESERT_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Black Eclipse outer-to-inner vortex gradient with particle densities and castle courtyard approaches; Sunspire Desert full dune patterns, oasis approaches, and multi-level Desert Ruins surroundings; residual interruptions at all prior sites.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV830::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and vortex/desert landmarks: Black Eclipse Zone full outer-to-inner vortex gradient with particle density layers, purple field extent, castle courtyard and throne approaches; Sunspire Desert full dune patterns, oasis approaches near Mirage Town and Desert Ruins, multi-level temple interiors; residual chambers at all prior sites including wetland boardwalks, forest perimeters, ice bridges, cave depths.

### Additional specialized Gen 1-9 NPC Aces (v83.0)
- Ghost/Dark/Dragon Ace at Black Eclipse full vortex gradient, castle courtyard, and residual throne approaches (Gengar, Umbreon, Giratina stub, Darkrai stub, Hydreigon)
- Ground/Rock/Fire Ace at Sunspire Desert full dunes, oasis approaches, and Desert Ruins lowest levels (Groudon stub, Rhyperior, Charizard, Mega Charizard notes, Garchomp)
- Water/Grass Ace at residual wetland refinements and Crystalwood edges (Swampert, Sceptile, Mega Swampert notes, Kyogre stub)
- Ice/Flying Ace at residual mountain summits and Glacier Pass edges (Abomasnow, Articuno, Mega Abomasnow notes, Rayquaza stub)
- Psychic/Fairy Ace at residual temple chambers (Gardevoir, Alakazam, Mega Gardevoir notes, Xerneas stub)
- Electric/Steel Ace at residual city connections (Ampharos, Magnezone, Mega Ampharos notes, Zekrom stub)
- Bug/Poison Ace at residual forest densities (Volcarona, Beedrill, Mega Scizor notes, Amoonguss)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, vortex gradients, desert dunes, oasis approaches, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v83.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, Black Eclipse full vortex gradient and castle courtyard, Sunspire Desert full dune patterns and oasis approaches, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact vortex particle densities, dune patterns, oasis placements, and castle courtyard layouts.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
