# Full Story Flow — Pokémon Eclipse: Asterra (v14.4)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v14.3 retained through Black Eclipse Zone vortex/castle approach, Frostpeak multi-peak refinements, residual chamber ultra-details, additional Aces, island interiors, specialized NPCs, rematches, Eclipse Arena.]

## Tidefall/Mistral island settlement interiors, Sunspire Desert approaches, residual interruptions, additional Aces (v14.4)

### Tidefall Island and Mistral Isle — expanded settlement interiors with precise dock angles
```
Tidefall_EventScript_SettlementInteriorV144::
	lockall
	msgbox Tidefall_Text_DockAngles, MSGBOX_DEFAULT
	msgbox Tidefall_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDEFALL_INTERIOR_RACE
	releaseall
	end

Tidefall_Text_NovaCompetitiveOnly:
	.string "Tidefall settlement. Precise dock angles.\n"
	.string "Building clusters. Mistral similar.\n"
	.string "Race me through the interiors. No help. Beat me.$"
```
Locked to Tidefall Island southwest dock and settlement building clusters, Mistral Isle isolated southeast dock and interiors on the official pixel map.

### Sunspire Desert — full dune patterns and oasis approaches near Desert Ruins / Mirage Town
Competitive Nova races across Sunspire Desert dune patterns, oasis approaches, and Desert Ruins multi-level exteriors. Nova: "Sunspire dunes. Oasis edges. Ruins approaches. No shortcuts. Prove yourself."

### Residual legendary site interruptions with competitive Nova
- Celebi residual at Celestia temple inner chambers: Nova races the stair approaches, no guidance.
- Rayquaza residual at Frostpeak peak summits: competitive interruptions on multi-peak snow gradients.
- Darkrai residual at Duskwood lake center: race the edge paths, strictly non-supportive.
- Giratina residual at Black Eclipse castle throne room + inner vortex: outer-to-inner gradient races only.

### Additional specialized Gen 1-9 NPC Aces
- Water Ace near Tidefall/Mistral docks (Gyarados, Swampert, Dondozo)
- Ground Ace near Sunspire Desert dunes (Sandslash, Hippowdon, Ting-Lu)
- Fire Ace near Aurora City warm roofs (Arcanine, Charizard, Skeledirge)
- Bug Ace near Emerald Grove ponds (Scizor, Volcarona, Lokix)
- Poison Ace near Azure Marshes boardwalks (Muk, Crobat, Grafaiai)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual sites, island interiors, and desert edges: no guidance or support.

### Journey-inspired QoL deepening
Intensity scaling and companion following extended to Tidefall/Mistral settlement interiors, Sunspire Desert dune/oasis approaches, and residual legendary chambers. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including islands and desert.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
