# Full Story Flow — Pokémon Eclipse: Asterra (v14.3)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v14.2 retained through Emerald Grove pond network, Route 19 coastal refinements, residual chamber ultra-details, additional Aces, island interiors, specialized NPCs, rematches, Eclipse Arena.]

## Black Eclipse Zone full vortex/castle approach, Frostpeak multi-peak refinements, additional Aces (v14.3)

### Black Eclipse Zone — outer-to-inner vortex gradient and castle courtyard approach
```
BlackEclipse_EventScript_VortexApproachV143::
	lockall
	msgbox BlackEclipse_Text_VortexGradient, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_VORTEX_RACE
	releaseall
	end

BlackEclipse_Text_NovaCompetitiveOnly:
	.string "Black Eclipse Zone. Outer purple field.\n"
	.string "Inner vortex gradient. Castle courtyard.\n"
	.string "Race me through the layers. No help. Beat me.$"
```
Locked to Black Eclipse Zone purple vortex particle density, outer field to inner ring, and castle courtyard on the official pixel map.

### Frostpeak Mountains — multi-peak snow density variations and distinct peak shapes
Competitive Nova races across Frostpeak multi-peak approaches with varying snow pixel gradients and distinct peak shapes. Nova: "Frostpeak peaks. Snow gradients. Distinct shapes. No shortcuts. Prove yourself."

### Additional specialized Gen 1-9 NPC Aces
- Ice Ace near Frostpeak peaks (Articuno, Glaceon, Baxcalibur)
- Rock Ace near Snowcrest Cave entrance (Golem, Tyranitar, Garganacl)
- Flying Ace near Glacier Pass ice bridges (Pidgeot, Staraptor, Corviknight)
- Psychic Ace near Celestia Highlands temple stairs (Alakazam, Gardevoir, Indeedee)
- Ghost Ace near Duskwood lake center (Gengar, Chandelure, Houndstone)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual sites and vortex edges: no guidance or support.

### Journey-inspired QoL deepening
Intensity scaling and companion following extended to Black Eclipse vortex gradient, Frostpeak multi-peak approaches, and remaining landmark edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
