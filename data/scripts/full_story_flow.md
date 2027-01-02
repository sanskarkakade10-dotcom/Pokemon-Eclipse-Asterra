# Full Story Flow — Pokémon Eclipse: Asterra (v93.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v92.0 retained through Aurora City warm roofs / Route 14, Iceveil Town snow-adjacent homes, Stormpeak City building clusters, Duskwood lake edge paths, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional Tidefall/Mistral island settlements, Sunspire Desert dunes/oasis, Desert Ruins multi-level, Emerald Grove ponds, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v93.0)

### Residual / mid-game landmark competitive Nova races and chamber stubs
```
Residual_EventScript_IslandsDesertGroveV930::
	lockall
	msgbox Residual_Text_IslandsDesertGroveDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ISLANDS_DESERT_GROVE_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Tidefall Island and Mistral Isle settlement interiors with precise dock plank angles and building clusters; Sunspire Desert full dune patterns and oasis approaches; Desert Ruins multi-level temple interiors and lowest floors; Emerald Grove southern pond network with small bridges and dense tree coverage; residual interruptions at all prior sites.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV930::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and island/desert/grove landmarks: Tidefall Island southwest dock and full settlement interiors (precise plank angles, building clusters matching pixel art coastal paths); Mistral Isle isolated southeast dock and full settlement interiors (building clusters, dock orientations); Sunspire Desert full dune patterns and oasis approaches near Mirage Town and Desert Ruins; Desert Ruins multi-level temple interiors and lowest floors (multi-floor layouts, dune surroundings); Emerald Grove southern pond network (small bridges, dense tree coverage, path curvatures); residual chambers at all prior sites including Aurora roofs, Iceveil homes, Stormpeak clusters, Duskwood paths, Route 12 bridges, Celestia temple, Harbor docks, islands, Snowcrest, Frostpeak, Black Eclipse vortex/castle, Crystalwood, Glacier Pass, Azure Marshes, Route 19.

### Additional specialized Gen 1-9 NPC Aces (v93.0)
- Water/Ground Ace at Tidefall/Mistral island settlements and coastal docks (Swampert, Gastrodon, Mega Swampert notes, Quagsire)
- Rock/Ground Ace at Sunspire Desert dune edges and Desert Ruins approaches (Tyranitar, Hippowdon, Mega Tyranitar notes, Rhyperior)
- Grass/Water Ace at Emerald Grove pond network and residual forest edges (Serperior, Vaporeon, Mega Venusaur notes, Ludicolo)
- Fire/Ground Ace at residual desert oasis and Mirage Town edges (Camerupt, Arcanine, Mega Camerupt notes, Ninetales)
- Bug/Flying Ace at residual grove and island tree clusters (Scizor, Yanmega, Mega Scizor notes, Vivillon)
- Dragon/Fairy Ace at residual highland and vortex edges (Dragapult, Togekiss, Mega Gardevoir notes, Goodra)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, island settlements, desert dunes, ruins interiors, grove ponds, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v93.0)
Intensity scaling and companion following extended to Tidefall/Mistral island settlements, Sunspire Desert dunes/oasis, Desert Ruins multi-level interiors, Emerald Grove pond network, and all prior residual legendary full chambers with additional ultra-precise details. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact dock plank angles, building cluster densities, dune patterns, pond bridge styles, tree density clusters, roof color counts, snow density gradients, vortex particle density, and temple exterior matching Gym 3.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
