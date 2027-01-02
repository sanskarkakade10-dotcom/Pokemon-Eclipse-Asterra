# Full Story Flow — Pokémon Eclipse: Asterra (v92.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v91.0 retained through Route 12 central river bridges, Route 17 Celestia temple multi-level approaches, Harbor City multi-building docks & industrial layouts, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional Aurora City forest-adjacent warm roofs / Route 14, Iceveil Town snow-adjacent homes, Stormpeak City building clusters, Duskwood lake edge paths, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v92.0)

### Residual / mid-game landmark competitive Nova races and chamber stubs
```
Residual_EventScript_AuroraIceveilStormpeakDuskwoodV920::
	lockall
	msgbox Residual_Text_AuroraIceveilStormpeakDuskwoodDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_AURORA_ICEVEIL_STORMPEAK_DUSKWOOD_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Aurora City warm roof clusters and Route 14 forest-adjacent paths; Iceveil Town snow-adjacent home clusters; Stormpeak City mountain building clusters and central layout; Duskwood lake edge paths and dusk-palette approaches; residual interruptions at all prior sites.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV920::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and city/town/forest landmarks: Aurora City forest-adjacent warm roof clusters (red/orange roof densities matching pixel art, Route 14 paths curving through dense trees toward western forests); Iceveil Town snow-adjacent home clusters (blue-roofed buildings nestled against snowy edges near Glacier Pass); Stormpeak City mountain building clusters (multi-structure layout on elevated terrain, central plaza approaches); Duskwood lake edge paths (purple-hued forest paths skirting the central lake, dusk palette matching Twilight Town approaches); residual chambers at all prior sites including Route 12 bridges, Celestia temple, Harbor docks, islands, Emerald Grove, Snowcrest, Frostpeak, Black Eclipse vortex/castle, Crystalwood, Desert Ruins, Glacier Pass, Azure Marshes, Route 19.

### Additional specialized Gen 1-9 NPC Aces (v92.0)
- Fire/Grass Ace at Aurora City warm roofs and Route 14 forest-adjacent paths (Charizard, Sceptile, Mega Charizard notes, Venusaur)
- Ice/Rock Ace at Iceveil Town snow-adjacent homes and residual Glacier approaches (Weavile, Tyranitar, Mega Tyranitar notes, Avalugg)
- Electric/Steel Ace at Stormpeak City building clusters and mountain approaches (Electivire, Metagross, Mega Metagross notes, Magnezone)
- Ghost/Dark Ace at Duskwood lake edge paths and residual Twilight approaches (Gengar, Umbreon, Mega Gengar notes, Dragapult)
- Water/Flying Ace at residual coastal edges near Aurora/Harbor (Gyarados, Pidgeot, Mega Gyarados notes, Pelipper)
- Psychic/Fairy Ace at residual highland edges near Celestia (Alakazam, Gardevoir, Mega Alakazam notes, Indeedee)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, Aurora roofs, Iceveil homes, Stormpeak clusters, Duskwood paths, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v92.0)
Intensity scaling and companion following extended to Aurora City warm roof clusters / Route 14, Iceveil Town snow-adjacent homes, Stormpeak City building clusters, Duskwood lake edge paths, and all prior residual legendary full chambers with additional ultra-precise details. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact roof color counts, snow density gradients, building cluster densities, lake edge path curvatures, tree density clusters, dock angles, bridge styles, vortex particle density, and temple exterior matching Gym 3.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
