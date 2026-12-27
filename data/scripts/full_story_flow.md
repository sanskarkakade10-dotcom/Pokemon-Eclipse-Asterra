# Full Story Flow — Pokémon Eclipse: Asterra (v33.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v32.0 retained through Frostpeak multi-peak, Black Eclipse full vortex/castle, more specialized Gen 1-9 NPCs, etc.]

## Tidefall/Mistral island full settlement interiors, Sunspire Desert full dune patterns and Desert Ruins multi-level, more specialized Gen 1-9 NPCs, Journey QoL deepening (v33.0)

### Tidefall Island / Mistral Isle — competitive Nova race stubs
```
Tidefall_EventScript_FullSettlementInteriorsRaceV330::
	lockall
	msgbox Tidefall_Text_FullSettlementDockAngles, MSGBOX_DEFAULT
	msgbox Tidefall_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDEFALL_ISLAND_RACE
	releaseall
	end

Tidefall_Text_NovaCompetitiveOnly:
	.string "Tidefall Island and Mistral Isle full settlement interiors with precise dock plank angles, building cluster counts, and coastal approaches.\n"
	.string "Race the islands. No support.$"
```
Locked to exact pixel-map Tidefall southwest settlement and Mistral southeast isolated dock.

### Sunspire Desert / Desert Ruins — competitive Nova race stubs
```
Desert_EventScript_FullDuneRuinsRaceV330::
	lockall
	msgbox Desert_Text_FullDunePatternsMultiLevel, MSGBOX_DEFAULT
	msgbox Desert_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SUNSPIRE_DESERT_RACE
	releaseall
	end

Desert_Text_NovaCompetitiveOnly:
	.string "Sunspire Desert full dune patterns and oasis approaches, Desert Ruins multi-level temple interiors and surrounding dunes.\n"
	.string "Race the dunes. No guidance.$"
```
Locked to exact pixel-map Sunspire Desert western approaches, Desert Ruins multi-level, Mirage Town edge.

### Additional specialized Gen 1-9 NPC Aces (v33.0)
- Water/Flying Ace on Tidefall/Mistral island docks and coastal islets (Gyarados, Pelipper, Wingull, Lapras, Corviknight)
- Ground/Rock Ace on Sunspire Desert dunes and Desert Ruins approaches (Garchomp, Steelix, Rhyperior, Excadrill, Tyranitar)
- Fire/Ground Ace on Desert Ruins multi-level and oasis (Camerupt, Torkoal, Magcargo, Hippowdon, Groudon-inspired)
- Bug/Grass Ace on island interiors and Emerald Grove edges (Scizor, Heracross, Leavanny, Roserade, Volcarona)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual island interiors, desert dunes, ruins multi-level, and remaining coastal edges: no guidance or support.

### Journey-inspired QoL deepening (v33.0)
Intensity scaling and companion following extended to Tidefall/Mistral island full settlement interiors with precise dock angles and building clusters, Sunspire Desert full dune patterns and Desert Ruins multi-level temple interiors, and all prior landmarks. Eclipse Arena rematch notes for island settlements, desert dunes, ruins multi-level, residual sites, and residual legendary interruptions, with following companions enabled near all refined landmarks including islands and desert edges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
