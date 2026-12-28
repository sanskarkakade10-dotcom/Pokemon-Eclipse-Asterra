# Full Story Flow — Pokémon Eclipse: Asterra (v44.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v43.0 retained through Tidefall Island and Mistral Isle settlement interiors, precise dock angles, building clusters, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, etc.]

## Sunspire Desert full dune patterns, Mirage Town building clusters, Desert Ruins multi-level interiors and residual lowest levels, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v44.0)

### Sunspire Desert / Mirage Town / Desert Ruins — competitive Nova race and residual stubs
```
Desert_EventScript_DuneRuinsRaceV440::
	lockall
	msgbox Desert_Text_DunePatternsBuildingClusters, MSGBOX_DEFAULT
	msgbox Desert_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_DESERT_RUINS_RACE
	releaseall
	end

Desert_Text_NovaCompetitiveOnly:
	.string "Sunspire Desert full dune patterns and oasis approaches, Mirage Town desert-edge building clusters, Desert Ruins multi-level temple interiors and surrounding dunes, residual legendary site ties at lowest levels.\n"
	.string "Race the dunes. No support.$"
```
Locked to exact pixel-map Sunspire Desert dune gradients, oasis pockets, Mirage Town warm-roof clusters, Desert Ruins multi-level temple stairs and chambers, Route 4/5 approaches, residual legendary interruptions at Desert Ruins lowest floor.

### Additional specialized Gen 1-9 NPC Aces (v44.0)
- Ground/Rock Ace on Sunspire Desert dunes and Desert Ruins approaches (Golem, Tyranitar, Rhyperior, Landorus, Groudon)
- Fire/Ground Ace on Mirage Town building clusters and oasis edges (Camerupt, Magcargo, Volcarona, Heatran, Groudon)
- Dragon/Ground Ace on multi-level Desert Ruins interiors and residual sites (Flygon, Garchomp, Goodra, Dragapult, Zygarde)
- Rock/Steel Ace on Desert Ruins temple chambers and surrounding dunes (Aggron, Metagross, Tyranitar, Stakataka, Dialga)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual desert dunes, Mirage Town clusters, Desert Ruins multi-level interiors, and legendary lowest-level sites: no guidance or support.

### Journey-inspired QoL deepening (v44.0)
Intensity scaling and companion following extended to Sunspire Desert full dune patterns, Mirage Town building clusters, Desert Ruins multi-level interiors, residual legendary lowest levels, coastal desert routes, and all prior landmarks. Eclipse Arena rematch notes for endgame desert zones, residual sites, and residual legendary interruptions, with following companions enabled near all refined landmarks including dune gradients and temple chamber layouts.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
