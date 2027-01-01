# Full Story Flow — Pokémon Eclipse: Asterra (v89.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v88.0 retained through Crystalwood Forest full lake perimeter, Duskwood full paths, Desert Ruins multi-level, Glacier Pass full ice bridges, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional Snowcrest Cave full multi-chamber ice formations and depths, Frostpeak Mountains multi-peak residual summits with snow pixel gradients and distinct peak shapes, Black Eclipse Zone inner vortex particle layers and multi-tower castle approaches/throne room, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v89.0)

### Residual legendary sites, cave/mountain/vortex landmarks — competitive Nova race and chamber stubs
```
Residual_EventScript_CaveMountainVortexV890::
	lockall
	msgbox Residual_Text_CaveMountainVortexDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_CAVE_MOUNTAIN_VORTEX_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Snowcrest Cave full multi-chamber ice formations and depths with ice crystal clusters and path curvatures; Frostpeak Mountains multi-peak residual summits with snow pixel gradients and distinct peak shapes; Black Eclipse Zone inner vortex particle layers and multi-tower castle approaches with throne room transitions; residual interruptions at all prior sites.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV890::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and cave/mountain/vortex landmarks: Snowcrest Cave full multi-chamber ice formations and depths (ice crystal clusters, path curvatures through chambers, entrance and full interiors); Frostpeak Mountains multi-peak residual summits with snow pixel gradients and distinct peak shapes (foothill approaches, summit details, residual Rayquaza sites); Black Eclipse Zone inner vortex particle layers and multi-tower castle approaches (throne room transitions, courtyard details, particle density layers, full approaches); residual chambers at all prior sites including Crystalwood lake perimeter, Duskwood paths, Desert Ruins interiors, Glacier Pass bridges, Azure Marshes, Emerald Grove, Route 19, islands, Route 16 approaches, highland temple.

### Additional specialized Gen 1-9 NPC Aces (v89.0)
- Ice/Rock Ace at Snowcrest Cave full multi-chamber depths and ice formations (Weavile, Tyranitar, Mega Abomasnow notes, Avalugg)
- Flying/Ice Ace at Frostpeak multi-peak summits and snow gradients (Articuno stub, Weavile, Mega Aerodactyl notes, Delibird)
- Dark/Ghost Ace at Black Eclipse inner vortex and castle approaches (Gengar, Umbreon, Mega Gengar notes, Mismagius)
- Dragon/Fairy Ace at residual mountain summits and prior highland sites (Dragonite, Gardevoir, Mega Gardevoir notes, Goodra)
- Electric/Ground Ace at residual vortex edges and prior approaches (Magnezone, Garchomp, Mega Garchomp notes, Rotom)
- Steel/Rock Ace at residual cave entrances and prior mountain foothills (Metagross, Tyranitar, Mega Metagross notes, Rhyperior)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, cave depths, mountain summits, vortex layers, castle approaches, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v89.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, Snowcrest Cave full multi-chamber ice formations, Frostpeak multi-peak summits, Black Eclipse inner vortex and castle approaches, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact ice crystal clusters, path curvatures, snow pixel gradients, peak shapes, vortex particle density, tower counts, throne room transitions, tree density clusters, dock plank angles, and bridge styles.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
