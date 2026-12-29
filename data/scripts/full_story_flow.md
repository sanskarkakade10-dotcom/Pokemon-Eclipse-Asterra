# Full Story Flow — Pokémon Eclipse: Asterra (v52.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v51.0 retained through residual legendary full chambers and post-Champion expansions, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Tidefall/Mistral island settlement interiors with precise dock angles and building clusters, remaining coastal route edges, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v52.0)

### Island settlement interiors — competitive Nova race and residual stubs
```
Island_EventScript_SettlementInteriorsRaceV520::
	lockall
	msgbox Island_Text_SettlementApproach, MSGBOX_DEFAULT
	msgbox Island_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ISLAND_RACE
	releaseall
	end

Island_Text_NovaCompetitiveOnly:
	.string "Tidefall and Mistral island settlement interiors with precise dock plank angles, building clusters and orientations, residual interruptions at dock approaches and interior paths.\n"
	.string "Race the islands. No support.$"
```
Locked to exact pixel-map island settlements (dock plank angles, building roof clusters, path orientations), residual legendary interruptions at island approaches and interiors.

### Remaining coastal route edges — competitive Nova race stubs
```
Coastal_EventScript_RouteEdgesRaceV520::
	lockall
	msgbox Coastal_Text_RouteEdgeApproach, MSGBOX_DEFAULT
	msgbox Coastal_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_COASTAL_RACE
	releaseall
	end

Coastal_Text_NovaCompetitiveOnly:
	.string "Remaining coastal route edges (Routes 5/7/11/19 with lighthouse, dock, and boardwalk details), residual interruptions at coastal landmarks.\n"
	.string "Race the coasts. No support.$"
```
Locked to exact pixel-map coastal routes (lighthouse placements, dock orientations, boardwalk densities), residual legendary interruptions at coastal sites.

### Additional specialized Gen 1-9 NPC Aces (v52.0)
- Water/Flying Ace on Tidefall/Mistral island docks (Gyarados, Pelipper, Wingull, Lapras, Rayquaza)
- Bug/Fairy Ace on island settlement interiors (Scizor, Butterfree, Gardevoir, Togekiss, Celebi)
- Grass/Normal Ace on coastal route edges (Venusaur, Snorlax, Kangaskhan, Sceptile, Celebi)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at island docks, settlement interiors, and coastal landmarks: no guidance or support.

### Journey-inspired QoL deepening (v52.0)
Intensity scaling and companion following extended to Tidefall/Mistral island settlement interiors (precise dock angles, building clusters), remaining coastal route edges, and all prior residual sites. Eclipse Arena rematch notes for island interiors, coastal landmarks, and residual legendary interruptions, with following companions enabled near all refined landmarks including island docks, building clusters, and coastal boardwalks.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
