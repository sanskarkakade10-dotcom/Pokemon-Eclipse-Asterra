# Full Story Flow — Pokémon Eclipse: Asterra (v15.2)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v15.1 retained through Emerald Grove ponds, Route 19 coastal, Azure boardwalks, residual edges.]

## Verdant Forest lake, Crystalwood/Duskwood lakes, Desert Ruins, Glacier/Snowcrest, residual chambers, additional Aces (v15.2)

### Verdant Forest — central lake boardwalks competitive Nova race
```
VerdantForest_EventScript_LakeBoardwalkRaceV152::
	lockall
	msgbox VerdantForest_Text_Lake, MSGBOX_DEFAULT
	msgbox VerdantForest_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_VERDANT_LAKE_RACE
	releaseall
	end

VerdantForest_Text_NovaCompetitiveOnly:
	.string "Verdant Forest central lake.\n"
	.string "Boardwalks through thick trees, dense coverage.\n"
	.string "Race me the lake. No help. Beat me.$"
```
Locked to Verdant Forest central lake boardwalks through thick trees on the official pixel map.

### Crystalwood Forest — large central lake perimeter competitive Nova race
```
Crystalwood_EventScript_LakePerimeterRaceV152::
	lockall
	msgbox Crystalwood_Text_Lake, MSGBOX_DEFAULT
	msgbox Crystalwood_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_CRYSTALWOOD_LAKE_RACE
	releaseall
	end

Crystalwood_Text_NovaCompetitiveOnly:
	.string "Crystalwood large central lake.\n"
	.string "Northern perimeter, boardwalk densities.\n"
	.string "Race me the perimeter. No support. Prove it.$"
```
Locked to Crystalwood Forest large central lake northern perimeter and boardwalk densities on the official pixel map.

### Duskwood — full edge paths competitive Nova race
```
Duskwood_EventScript_FullPathsRaceV152::
	lockall
	msgbox Duskwood_Text_Paths, MSGBOX_DEFAULT
	msgbox Duskwood_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_DUSKWOOD_PATHS_RACE
	releaseall
	end

Duskwood_Text_NovaCompetitiveOnly:
	.string "Duskwood full edge paths.\n"
	.string "To Twilight, lake center densities.\n"
	.string "Race me the paths. No guidance.$"
```
Locked to Duskwood full edge paths to Twilight on the official pixel map.

### Sunspire Desert / Desert Ruins — dune patterns and multi-level interiors competitive Nova race
```
DesertRuins_EventScript_DunesInteriorsRaceV152::
	lockall
	msgbox DesertRuins_Text_Dunes, MSGBOX_DEFAULT
	msgbox DesertRuins_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_DESERT_RUINS_RACE
	releaseall
	end

DesertRuins_Text_NovaCompetitiveOnly:
	.string "Sunspire Desert dunes and Desert Ruins.\n"
	.string "Multi-level interiors, lowest floors.\n"
	.string "Race me the ruins. No help.$"
```
Locked to Sunspire Desert dune patterns and Desert Ruins multi-level interiors/lowest floors on the official pixel map.

### Glacier Pass / Snowcrest Cave — ice bridges and full chambers competitive Nova race
```
GlacierPass_EventScript_IceBridgesRaceV152::
	lockall
	msgbox GlacierPass_Text_Ice, MSGBOX_DEFAULT
	msgbox GlacierPass_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_GLACIER_SNOWCREST_RACE
	releaseall
	end

GlacierPass_Text_NovaCompetitiveOnly:
	.string "Glacier Pass ice bridges.\n"
	.string "Snowcrest Cave full multi-chamber depths.\n"
	.string "Race me the ice. No support.$"
```
Locked to Glacier Pass ice bridges and Snowcrest Cave full multi-chamber ice formations and depths on the official pixel map.

### Additional specialized Gen 1-9 NPC Aces (v15.2)
- Water Ace near Verdant Forest lake boardwalks (Gyarados, Swampert, Dondozo)
- Grass Ace near Crystalwood lake perimeter (Venusaur, Rillaboom, Meowscarada)
- Ghost Ace near Duskwood full paths (Gengar, Mimikyu, Flutter Mane)
- Ground Ace near Sunspire Desert dunes (Garchomp, Great Tusk, Clodsire)
- Ice Ace near Glacier Pass / Snowcrest (Mamoswine, Baxcalibur, Cetitan)
- Rock Ace near Desert Ruins multi-level (Tyranitar, Garganacl, Iron Thorns)
- Dragon Ace near residual Black Eclipse approaches (Dragonite, Dragapult, Baxcalibur)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, forests, desert, mountains, and gym interiors: no guidance or support.

### Residual legendary full chamber refinements (v15.2)
- Celebi: Crystalwood lake northern perimeter with refined boardwalk densities and inner depths.
- Rayquaza: Frostpeak multi-peak summits with snow pixel gradients and Glacier Pass ice bridge edges.
- Darkrai: Duskwood lake center path densities to Twilight full paths.
- Giratina: Black Eclipse outer-to-inner vortex gradient, castle courtyard, and throne room.
- Celestia temple inner tiers with exact stair counts.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Journey-inspired QoL deepening (v15.2)
Intensity scaling and companion following extended to Verdant Forest lake boardwalks, Crystalwood large lake, Duskwood full paths, Sunspire Desert/Desert Ruins, Glacier Pass/Snowcrest Cave, and remaining residual full chambers. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including forest lakes, desert ruins, mountain chambers, and island docks.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
