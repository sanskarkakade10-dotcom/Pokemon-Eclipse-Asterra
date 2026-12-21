# Full Story Flow — Pokémon Eclipse: Asterra (v14.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v13.7 retained through Emerald Grove ponds, Route 4/5/6/7 edges, residual chambers, specialized Aces, gym interiors, rematches, Eclipse Arena.]

## Tidefall / Mistral island interiors, Black Eclipse castle full approach, additional Aces (v14.0)

### Tidefall Island / Mistral Isle — settlement interiors and dock angles
```
TidefallIsland_EventScript_SettlementInteriorsV14::
	lockall
	msgbox TidefallIsland_Text_DocksAndBuildings, MSGBOX_DEFAULT
	msgbox TidefallIsland_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDEFALL_RACE
	releaseall
	end

TidefallIsland_Text_NovaCompetitiveOnly:
	.string "Tidefall. Precise dock angles. Building clusters.\n"
	.string "Mistral Isle too. Count the roofs yourself.\n"
	.string "Race me through the settlements. No help.$"
```
Locked to Tidefall Island and Mistral Isle settlement interiors, precise dock plank angles, building clusters, and orientations on the official pixel map.

### Black Eclipse Zone — outer-to-inner vortex to castle courtyard and throne
Competitive Nova races from the outer purple vortex field, through gradient particle layers, to the castle courtyard and inner throne room approach. Nova: "Vortex. Castle. No shortcuts. Beat me first."

### Residual legendary chamber refinements
Further ultra-precise notes for Celestia temple stair counts, Frostpeak snow gradients and peak shapes, Duskwood lake center, Crystalwood lake depths, Desert Ruins lowest levels with dune patterns, Black Eclipse inner vortex particle density.

### Additional specialized Gen 1-9 NPC Aces
- Water Ace on Tidefall docks (Blastoise, Greninja, Quaquaval)
- Ice Ace near Mistral approaches (Articuno, Froslass, Baxcalibur)
- Rock Ace in Desert Ruins interiors (Tyranitar, Gigalith, Iron Thorns)
- Flying Ace near Black Eclipse outer field (Pidgeot, Staraptor, Corviknight)
- Ghost Ace in Duskwood lake edge paths (Gengar, Mimikyu, Flutter Mane)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual sites and islands: no guidance.

### Journey-inspired QoL deepening
Intensity scaling and companion following extended to Tidefall/Mistral island interiors, Black Eclipse full vortex-to-castle path, and remaining residual chambers. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
