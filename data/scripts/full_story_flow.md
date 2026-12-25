# Full Story Flow — Pokémon Eclipse: Asterra (v17.9)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v17.8 retained through Azure Marshes boardwalks, Emerald Grove ponds, Water/Grass Aces, Celestia Highlands temple multi-level approaches, residual Celebi chambers, Psychic/Fairy Aces, Black Eclipse vortex, islands, mountains, deserts, etc.]

## Sunspire Desert dunes, Desert Ruins multi-level, more specialized Aces (v17.9)

### Sunspire Desert — competitive Nova race stubs
```
SunspireDesert_EventScript_DuneRaceV179::
	lockall
	msgbox SunspireDesert_Text_DunePatterns, MSGBOX_DEFAULT
	msgbox SunspireDesert_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SUNSPIRE_DESERT_RACE
	releaseall
	end

SunspireDesert_Text_NovaCompetitiveOnly:
	.string "Sunspire Desert full dune patterns and oasis approaches.\n"
	.string "Multi-level Desert Ruins nearby. Route 4 western edge.\n"
	.string "Race the dunes. No help.$"
```
Locked to exact pixel-map Sunspire Desert dune gradients, oasis pockets, surrounding sand density, and Route 4/5 approaches.

### Desert Ruins — competitive Nova race stubs
```
DesertRuins_EventScript_MultiLevelRaceV179::
	lockall
	msgbox DesertRuins_Text_MultiLevelInteriors, MSGBOX_DEFAULT
	msgbox DesertRuins_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_DESERT_RUINS_RACE
	releaseall
	end

DesertRuins_Text_NovaCompetitiveOnly:
	.string "Desert Ruins multi-level temple interiors and surrounding dunes.\n"
	.string "Lowest floors hold residual Catalyst fragments. No guidance.\n"
	.string "Race the ruins. No help.$"
```
Locked to exact pixel-map Desert Ruins multi-level structure, dune surroundings, and residual lowest-level chambers.

### Additional specialized Gen 1-9 NPC Aces (v17.9)
- Ground Ace near Sunspire Desert dunes and Route 4 (Garchomp, Excadrill, Hippowdon, Sandaconda)
- Rock Ace near Desert Ruins multi-level and oasis edges (Tyranitar, Gigalith, Lycanroc, Stonjourner)
- Additional Ground/Rock/Fire mix near desert-coast transitions and Mirage Town edges

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, temple tiers, vortex gradients, castle interiors, island interiors, coastal islets, northern mountain edges, cave interiors, marshes, groves, desert dunes, ruins interiors, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v17.9)
Intensity scaling and companion following extended to Sunspire Desert full dune patterns (sand gradients, oasis densities), Desert Ruins multi-level interiors (stair counts, chamber depths), residual legendary full chambers, Frostpeak multi-peak summits, Snowcrest Cave full chambers, Glacier Pass ice bridges, Azure Marshes boardwalks, Emerald Grove ponds, Tidefall/Mistral island interiors, coastal islets, Celestia temple tiers, Black Eclipse vortex particle fields, and all route edges. Eclipse Arena rematch notes for desert, ruins, and residual sites, with following companions enabled near all refined landmarks including dunes, ruins floors, boardwalks, ponds, temple tiers, peak summits, lake centers, island docks, coastal islets, ice bridges, and vortex particle fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
