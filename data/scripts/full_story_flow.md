# Full Story Flow — Pokémon Eclipse: Asterra (v85.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v84.0 retained through Tidefall/Mistral island settlements, coastal approaches, Emerald Grove ponds, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional Frostpeak Mountains full multi-peak interiors with snow density variations, Snowcrest Cave full multi-chamber ice formations, Glacier Pass ice bridges refinements, Stormpeak City / Iceveil Town building clusters, Route 15 approaches, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v85.0)

### Residual legendary sites, northern mountain / cave / city interiors — competitive Nova race and chamber stubs
```
Residual_EventScript_NorthernMountainsV850::
	lockall
	msgbox Residual_Text_NorthernMountainDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_NORTHERN_MOUNTAINS_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Frostpeak Mountains full multi-peak interiors with snow density variations and distinct peak shapes; Snowcrest Cave full multi-chamber ice formations and depths; Glacier Pass ice bridges and snow gradients; Stormpeak City and Iceveil Town building clusters; Route 15 full approaches; residual interruptions at all prior sites.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV850::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and northern landmarks: Frostpeak Mountains multi-peak with varying snow pixel gradients and distinct shapes; Snowcrest Cave entrance and full multi-chamber ice formations, depths; Glacier Pass ice bridges, snow gradients; Stormpeak City central building clusters and mountain approaches; Iceveil Town snow-adjacent homes; Route 15 full path to Snowcrest Cave / Frostpeak foothills; residual chambers at all prior sites including vortex gradients, desert dunes, island docks, grove ponds, wetland boardwalks, forest perimeters.

### Additional specialized Gen 1-9 NPC Aces (v85.0)
- Ice/Flying Ace at Frostpeak multi-peak summits and Snowcrest Cave chambers (Abomasnow, Articuno, Mega Abomasnow notes, Rayquaza stub, Delibird)
- Rock/Ground Ace at Glacier Pass ice bridges and Route 15 foothills (Tyranitar, Rhyperior, Landorus, Groudon stub)
- Electric/Steel Ace at Stormpeak City building clusters (Ampharos, Magnezone, Mega Ampharos notes, Zekrom stub, Rotom)
- Normal/Ice Ace at Iceveil Town homes (Snorlax, Mamoswine, Mega Lopunny notes)
- Dragon/Flying Ace at residual mountain edges (Salamence, Garchomp, Mega Salamence notes, Rayquaza stub)
- Psychic/Fairy Ace at residual temple and highland connections (Gardevoir, Alakazam, Mega Gardevoir notes, Xerneas stub)
- Bug/Poison Ace at residual forest densities near northern approaches (Volcarona, Beedrill, Mega Scizor notes, Amoonguss)
- Ghost/Dark Ace at residual vortex and Duskwood edges (Gengar, Umbreon, Darkrai stub, Giratina stub)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, mountain peaks, cave depths, ice bridges, city clusters, Route 15 approaches, island docks, coastal paths, grove ponds, vortex gradients, desert dunes, oasis approaches, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v85.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, Frostpeak multi-peak interiors with snow density variations, Snowcrest Cave multi-chamber ice formations, Glacier Pass ice bridges, Stormpeak/Iceveil building clusters, Route 15 approaches, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact snow pixel gradients, ice formation details, building roof clusters, bridge styles, and path curvatures.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
