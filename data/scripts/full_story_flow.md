# Full Story Flow — Pokémon Eclipse: Asterra (v16.5)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v16.4 retained through Tidefall/Mistral interiors, Route 5/7 coastal desert edges, Fairy/Ghost/Dragon Aces, residual refinements.]

## Snowcrest Cave full chambers, Glacier Pass ice bridges, Ice/Rock/Flying Aces, residual refinements (v16.5)

### Snowcrest Cave — multi-chamber ice formations competitive Nova race
```
Snowcrest_EventScript_ChambersRaceV165::
	lockall
	msgbox Snowcrest_Text_Chambers, MSGBOX_DEFAULT
	msgbox Snowcrest_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SNOWCREST_CHAMBERS_RACE
	releaseall
	end

Snowcrest_Text_NovaCompetitiveOnly:
	.string "Snowcrest Cave full multi-chamber ice formations.\n"
	.string "Entrance depths, ice bridges, Frostpeak foothill connections.\n"
	.string "Race me the chambers. No help. Beat me.$"
```
Locked to Snowcrest Cave entrance and depths on the official pixel map.

### Glacier Pass — ice bridges and snow gradients competitive Nova race
```
Glacier_EventScript_IceBridgesRaceV165::
	lockall
	msgbox Glacier_Text_IceBridges, MSGBOX_DEFAULT
	msgbox Glacier_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_GLACIER_BRIDGES_RACE
	releaseall
	end

Glacier_Text_NovaCompetitiveOnly:
	.string "Glacier Pass ice bridges and snow gradients.\n"
	.string "Connections between Iceveil Town and Stormpeak City.\n"
	.string "Race me the pass. No support.$"
```
Locked to Glacier Pass ice bridges on the official pixel map.

### Residual legendary chamber refinements (v16.5)
- Celebi: Crystalwood lake depths with refined boardwalk densities.
- Rayquaza: Frostpeak multi-peak summits with exact snow pixel gradients and Snowcrest Cave chamber links.
- Darkrai: Duskwood lake center with dusk-palette path orientations.
- Giratina: Black Eclipse castle throne room + inner vortex particle density layers.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v16.5)
- Ice Ace near Snowcrest Cave / Frostpeak foothills (Froslass, Baxcalibur, Cetitan)
- Rock Ace near Glacier Pass / Route 15 (Tyranitar, Garganacl, Kleavor)
- Flying Ace near Stormpeak City approaches (Staraptor, Corviknight, Kilowattrel)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, cave interiors, ice bridges, island docks, coastal edges, and vortex fields: no guidance or support.

### Journey-inspired QoL deepening (v16.5)
Intensity scaling and companion following extended to Snowcrest Cave full chambers, Glacier Pass ice bridges, residual legendary full chambers with refined stair counts / snow gradients / vortex layers / lake centers, and remaining mountain route edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including ice caves, snow gradients, dock angles, and vortex outer fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
