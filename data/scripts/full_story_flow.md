# Full Story Flow — Pokémon Eclipse: Asterra (v67.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v66.0 retained through Frostpeak Mountains multi-peak snow gradients, Snowcrest Cave full chambers, Glacier Pass ice bridges, Iceveil/Stormpeak clusters, more specialized Ice/Rock/Flying Gen 1-9 NPCs, residual interruptions (esp. Rayquaza), Journey QoL deepening, etc.]

## Tidefall Island and Mistral Isle settlement interiors with precise dock angles and building clusters, more specialized Water/Flying/Grass/Bug Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v67.0)

### Tidefall Island / Mistral Isle — competitive Nova race and island stubs
```
Tidefall_EventScript_SettlementRaceV670::
	lockall
	msgbox Tidefall_Text_DockAngles, MSGBOX_DEFAULT
	msgbox Tidefall_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDEFALL_RACE
	releaseall
	end

Tidefall_Text_NovaCompetitiveOnly:
	.string "Tidefall Island southwest dock and full settlement interiors with precise plank angles and building clusters.\n"
	.string "Mistral Isle isolated southeast dock and full settlement interiors. Race the islands. No support.$"

Mistral_EventScript_SettlementRaceV670::
	lockall
	msgbox Mistral_Text_BuildingClusters, MSGBOX_DEFAULT
	msgbox Tidefall_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_MISTRAL_RACE
	releaseall
	end
```
Locked to exact pixel-map Tidefall Island southwest dock and full settlement interiors with precise plank angles and building clusters, Mistral Isle isolated southeast dock and full settlement interiors with building clusters.

### Additional specialized Gen 1-9 NPC Aces (v67.0)
- Water/Flying Ace on Tidefall Island docks (Squirtle, Wartortle, Blastoise, Wingull, Pelipper)
- Flying/Water Ace near Mistral Isle settlement (Pidgey, Pidgeotto, Pidgeot, Psyduck, Golduck)
- Grass/Bug Ace in island interiors (Oddish, Gloom, Vileplume, Caterpie, Butterfree)
- Bug/Water Ace on coastal approaches (Weedle, Kakuna, Beedrill, Magikarp, Gyarados)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at island docks, settlement interiors, and coastal approaches: no guidance or support.

### Journey-inspired QoL deepening (v67.0)
Intensity scaling and companion following extended to Tidefall Island and Mistral Isle settlement interiors with precise dock angles and building clusters, and all prior residual sites. Eclipse Arena rematch notes for the islands, with following companions enabled near all refined landmarks including precise dock plank angles and building clusters.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
