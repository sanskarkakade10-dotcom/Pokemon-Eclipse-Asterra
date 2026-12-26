# Full Story Flow — Pokémon Eclipse: Asterra (v29.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v28.0 retained through Black Eclipse Zone full vortex gradient refinements with particle density layers and multi-tower heights, deeper residual Giratina chambers, Route 17 full Celestia temple multi-level approaches with exact stair counts and tree densities, deeper residual Celebi chambers, more Psychic/Fairy/Dark/Ghost/Dragon Aces, etc.]

## Tidefall/Mistral island settlement interiors with precise dock angles, northern Frostpeak/Snowcrest approaches, desert dune patterns, more specialized Gen 1-9 NPCs, Journey QoL deepening (v29.0)

### Tidefall Island — competitive Nova race stubs
```
TidefallIsland_EventScript_SettlementInteriorRaceV290::
	lockall
	msgbox TidefallIsland_Text_SettlementInterior, MSGBOX_DEFAULT
	msgbox TidefallIsland_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDEFALL_ISLAND_INTERIOR_RACE
	releaseall
	end

TidefallIsland_Text_NovaCompetitiveOnly:
	.string "Tidefall Island settlement interiors with precise wooden dock angles and building clusters.\n"
	.string "Race the island. No help.$"
```
Locked to exact pixel-map Tidefall Island small settlement, wooden dock, and southwest isolation.

### Mistral Isle — competitive Nova race stubs
```
MistralIsle_EventScript_SettlementInteriorRaceV290::
	lockall
	msgbox MistralIsle_Text_SettlementInterior, MSGBOX_DEFAULT
	msgbox MistralIsle_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_MISTRAL_ISLE_INTERIOR_RACE
	releaseall
	end

MistralIsle_Text_NovaCompetitiveOnly:
	.string "Mistral Isle settlement interiors with precise dock angles, hill approaches, and building clusters.\n"
	.string "Race the isle. No help.$"
```
Locked to exact pixel-map Mistral Isle isolated southeast settlement, dock, and hill.

### Frostpeak Mountains / Snowcrest Cave — competitive Nova race stubs
```
Frostpeak_EventScript_MultiPeakApproachRaceV290::
	lockall
	msgbox Frostpeak_Text_MultiPeakSnowGradients, MSGBOX_DEFAULT
	msgbox Frostpeak_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_FROSTPEAK_APPROACH_RACE
	releaseall
	end

Frostpeak_Text_NovaCompetitiveOnly:
	.string "Frostpeak Mountains multi-peak snow density variations and Snowcrest Cave full multi-chamber ice formations.\n"
	.string "Deeper residual Rayquaza chambers at peak summits.\n"
	.string "Race the approaches. No help.$"
```
Locked to exact pixel-map Frostpeak multi-peak snow gradients, Snowcrest Cave entrance and depths, Glacier Pass ice bridges.

### Sunspire Desert — competitive Nova race stubs
```
SunspireDesert_EventScript_DunePatternRaceV290::
	lockall
	msgbox SunspireDesert_Text_DunePatternsOasis, MSGBOX_DEFAULT
	msgbox SunspireDesert_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SUNSPIRE_DUNE_RACE
	releaseall
	end

SunspireDesert_Text_NovaCompetitiveOnly:
	.string "Sunspire Desert full dune patterns, oasis approaches, and Desert Ruins multi-level interiors.\n"
	.string "Race the dunes. No help.$"
```
Locked to exact pixel-map Sunspire Desert dunes, oasis pockets, Desert Ruins multi-level temple, Mirage Town edge.

### Additional specialized Gen 1-9 NPC Aces (v29.0)
- Water/Flying Ace on Tidefall and Mistral island interiors and docks (Gyarados, Pelipper, Wingull, Squirtle line, Totodile line)
- Ice/Rock Ace on Frostpeak multi-peak approaches and Snowcrest Cave chambers (Abomasnow, Avalugg, Tyranitar, Steelix, Glaceon)
- Ground/Fire Ace on Sunspire Desert dune edges and Desert Ruins lower levels (Hippowdon, Camerupt, Groudon-inspired, Torchic line, Cyndaquil line)
- Bug/Grass Ace on island and desert-adjacent coastal paths (Scizor, Heracross, Sceptile line, Chikorita line)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, island docks, mountain summits, desert dunes, vortex gradients, temple tiers, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v29.0)
Intensity scaling and companion following extended to Tidefall/Mistral island settlement interiors with precise dock angles, Frostpeak multi-peak snow gradients and Snowcrest Cave full chambers, Sunspire Desert dune patterns and oasis approaches, Desert Ruins multi-level interiors, and all prior landmarks. Eclipse Arena rematch notes for island docks, mountain peaks, desert dunes, residual chambers, vortex layers, temple stairs, highland paths, and residual sites, with following companions enabled near all refined landmarks including island interiors, peak summits, dune edges, and route edges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
