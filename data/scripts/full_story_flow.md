# Full Story Flow — Pokémon Eclipse: Asterra (v91.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v90.0 retained through Tidefall Island and Mistral Isle full settlement interiors with precise dock plank angles and building clusters, Route 5/7 coastal paths, Emerald Grove full pond network refinements, Snowcrest Cave full multi-chamber ice formations, Frostpeak multi-peak residual summits with snow pixel gradients, Black Eclipse Zone inner vortex particle layers and multi-tower castle approaches/throne room, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional Route 12 central river bridges, Route 17 Celestia temple multi-level approaches, Harbor City multi-building docks & industrial layouts, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v91.0)

### Residual / mid-game landmark competitive Nova races and chamber stubs
```
Residual_EventScript_RiverTempleHarborV910::
	lockall
	msgbox Residual_Text_RiverTempleHarborDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RIVER_TEMPLE_HARBOR_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Route 12 central river bridges with exact plank styles and conduit flow; Route 17 Celestia Highlands temple multi-level stairs and highland approaches; Harbor City multi-building docks, industrial layouts and lighthouse; residual interruptions at all prior sites.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV910::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and river/temple/harbor landmarks: Route 12 central river bridges (wooden/stone plank styles, river conduit, multiple crossings connecting highlands to southern routes, path curvatures matching pixel art); Route 17 Celestia Highlands temple multi-level approaches (exact stair counts ascending the central highlands, multi-tier temple exterior matching Gym 3, dense highland tree clusters, residual Psychic site chambers); Harbor City multi-building docks and industrial layouts (southeast docks with plank angles, lighthouse, warehouse clusters, Route 3/19 coastal connections); residual chambers at all prior sites including Tidefall/Mistral full settlement interiors, Emerald Grove pond network, Snowcrest Cave chambers, Frostpeak summits, Black Eclipse vortex/castle, Crystalwood lake, Duskwood paths, Desert Ruins, Glacier Pass, Azure Marshes, Route 19 coastal.

### Additional specialized Gen 1-9 NPC Aces (v91.0)
- Water/Steel Ace at Harbor City multi-building docks and industrial layouts (Empoleon, Metagross, Mega Metagross notes, Samurott)
- Psychic/Fairy Ace at Route 17 Celestia temple multi-level stairs and residual highland chambers (Alakazam, Gardevoir, Mega Alakazam notes, Indeedee)
- Flying/Water Ace at Route 12 central river bridges and conduit (Gyarados, Pidgeot, Mega Gyarados notes, Pelipper)
- Ground/Rock Ace at residual desert/coastal edges approaching Harbor (Garchomp, Tyranitar, Mega Garchomp notes, Rhyperior)
- Dragon/Flying Ace at residual highland approaches and Black Eclipse outer field (Dragonite, Salamence, Mega Salamence notes, Noivern)
- Ghost/Dark Ace at residual Duskwood/Twilight edges near Route 18/19 (Gengar, Hydreigon, Mega Gengar notes, Dragapult)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, river bridges, temple stairs, Harbor docks, island settlements, coastal paths, grove ponds, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v91.0)
Intensity scaling and companion following extended to Route 12 central river bridges, Route 17 Celestia temple multi-level approaches, Harbor City multi-building docks & industrial layouts, and all prior residual legendary full chambers with additional ultra-precise details. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact bridge plank styles, river conduit flow, temple stair counts, dock plank angles, building clusters, pond bridge styles, tree density clusters, coastal path curvatures, islet positions, snow pixel gradients, vortex particle density, and highland temple exterior matching Gym 3.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
