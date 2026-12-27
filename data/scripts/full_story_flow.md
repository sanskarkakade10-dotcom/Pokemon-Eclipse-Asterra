# Full Story Flow — Pokémon Eclipse: Asterra (v40.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v39.0 retained through Frostpeak Mountains multi-peak snow density variations and distinct peak shapes, Snowcrest Cave full multi-chamber ice formations and depths, Glacier Pass ice bridges and snow gradients, more specialized Gen 1-9 NPCs, residual Rayquaza interruptions, etc.]

## Sunspire Desert full dune patterns and oasis approaches, Mirage Town desert-edge building clusters, Desert Ruins multi-level temple interiors, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v40.0)

### Sunspire Desert / Mirage Town / Desert Ruins — competitive Nova race stubs
```
Sunspire_EventScript_DesertDunesRaceV400::
	lockall
	msgbox Sunspire_Text_DunePatternsApproaches, MSGBOX_DEFAULT
	msgbox Sunspire_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SUNSPIRE_RACE
	releaseall
	end

Sunspire_Text_NovaCompetitiveOnly:
	.string "Sunspire Desert full dune patterns and oasis approaches, Mirage Town desert-edge building clusters, Desert Ruins multi-level temple interiors and surrounding dunes.\n"
	.string "Race the dunes. No support.$"
```
Locked to exact pixel-map Sunspire Desert dune patterns, Mirage Town at desert edge, Desert Ruins multi-level temple structure, Route 4 western approaches, Route 5 southern coastal desert edge.

### Additional specialized Gen 1-9 NPC Aces (v40.0)
- Ground/Rock Ace on Sunspire Desert full dune patterns and oasis approaches (Sandshrew, Sandslash, Hippowdon, Excadrill, Landorus)
- Fire/Ground Ace on Mirage Town desert-edge building clusters (Ninetales, Arcanine, Camerupt, Torkoal, Heatran)
- Psychic/Ground Ace on Desert Ruins multi-level temple interiors and lowest floors (Hypno, Alakazam, Claydol, Bronzong, Jirachi)
- Dragon/Ground Ace on residual desert sites and dune edges (Flygon, Garchomp, Salamence, Hydreigon, Zygarde)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual desert dunes, oasis approaches, temple interiors, and coastal edges: no guidance or support.

### Journey-inspired QoL deepening (v40.0)
Intensity scaling and companion following extended to Sunspire Desert full dune patterns, Mirage Town desert-edge clusters, Desert Ruins multi-level interiors, Route 4/5 approaches, and all prior landmarks. Eclipse Arena rematch notes for desert zones, residual sites, and residual legendary interruptions, with following companions enabled near all refined landmarks including dune patterns and temple stairs.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
