# Full Story Flow — Pokémon Eclipse: Asterra (v84.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v83.0 retained through Black Eclipse full vortex gradient and castle courtyard, Sunspire Desert full dune patterns and oasis approaches, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional Tidefall Island and Mistral Isle full settlement interiors with precise dock angles and building clusters, Route 5/7 coastal approaches, Emerald Grove pond network refinements, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v84.0)

### Residual legendary sites, island/coastal/grove interiors — competitive Nova race and chamber stubs
```
Residual_EventScript_IslandCoastalV840::
	lockall
	msgbox Residual_Text_IslandCoastalDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ISLAND_COASTAL_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Tidefall Island and Mistral Isle full settlement interiors with precise dock plank angles, building clusters, and coastal approaches; Route 5/7 full coastal paths with islet connections; Emerald Grove pond network refinements with small bridges and path curvatures; residual interruptions at all prior sites.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV840::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and island/coastal/grove landmarks: Tidefall Island (southwest) full settlement interiors with multiple buildings, dock orientations and plank angles, surrounding islets; Mistral Isle (southeast) full settlement with building clusters, dock angles, mountain peak; Route 5 southern coastal desert edge and Route 7 southern coastal path with small bridges/islets; Emerald Grove full pond network with dense trees, small bridges, path curvatures; residual chambers at all prior sites including vortex gradients, desert dunes, wetland boardwalks, forest perimeters, ice bridges, cave depths.

### Additional specialized Gen 1-9 NPC Aces (v84.0)
- Water/Flying Ace at Tidefall/Mistral island docks and coastal approaches (Gyarados, Pelipper, Mega Gyarados notes, Kyogre stub, Swanna)
- Ground/Rock Ace at Route 5 coastal desert edge and Sunspire approaches (Hippowdon, Tyranitar, Landorus, Groudon stub)
- Grass/Bug Ace at Emerald Grove pond network and Verdant edges (Venusaur, Scizor, Serperior, Mega Beedrill notes, Celebi stub)
- Ice/Flying Ace at residual mountain summits and Glacier Pass edges (Abomasnow, Articuno, Mega Abomasnow notes, Rayquaza stub)
- Psychic/Fairy Ace at residual temple chambers (Gardevoir, Alakazam, Mega Gardevoir notes, Xerneas stub)
- Electric/Steel Ace at residual city connections (Ampharos, Magnezone, Mega Ampharos notes, Zekrom stub)
- Bug/Poison Ace at residual forest densities (Volcarona, Beedrill, Mega Scizor notes, Amoonguss)
- Ghost/Dark Ace at residual vortex and Duskwood edges (Gengar, Umbreon, Darkrai stub, Giratina stub)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, island docks, coastal paths, grove ponds, vortex gradients, desert dunes, oasis approaches, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v84.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, Tidefall/Mistral island full settlement interiors with precise dock angles and building clusters, Route 5/7 coastal approaches, Emerald Grove pond network refinements, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact dock plank angles, building roof clusters, pond densities, coastal islet placements, and path curvatures.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
