# Full Story Flow — Pokémon Eclipse: Asterra (v43.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v42.0 retained through Frostpeak Mountains residual summits, Snowcrest Cave full chambers, Glacier Pass ice bridges, more specialized Gen 1-9 NPCs, residual interruptions, etc.]

## Tidefall Island and Mistral Isle settlement interiors, precise dock angles, building clusters, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v43.0)

### Tidefall Island / Mistral Isle — competitive Nova race and residual stubs
```
Island_EventScript_SettlementRaceV430::
	lockall
	msgbox Island_Text_DockAnglesBuildingClusters, MSGBOX_DEFAULT
	msgbox Island_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ISLAND_SETTLEMENT_RACE
	releaseall
	end

Island_Text_NovaCompetitiveOnly:
	.string "Tidefall Island and Mistral Isle full settlement interiors, precise dock plank angles and orientations, building clusters, coastal approaches, residual legendary site ties.\n"
	.string "Race the docks. No support.$"
```
Locked to exact pixel-map Tidefall and Mistral island settlements, dock angles, building roof clusters, coastal islets, Route 5/7 approaches, residual legendary interruptions at island sites.

### Additional specialized Gen 1-9 NPC Aces (v43.0)
- Water/Flying Ace on Tidefall/Mistral docks and coastal approaches (Gyarados, Swanna, Pelipper, Corviknight, Lugia)
- Water/Fairy Ace on island settlement interiors and residual sites (Milotic, Primarina, Azumarill, Togekiss, Manaphy)
- Psychic/Water Ace on island interiors and coastal paths (Slowking, Starmie, Alakazam, Malamar, Mewtwo)
- Dragon/Water Ace on multi-island approaches and residual interruptions (Dragonite, Kingdra, Goodra, Dragapult, Palkia)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual island docks, settlement interiors, coastal approaches, and legendary sites: no guidance or support.

### Journey-inspired QoL deepening (v43.0)
Intensity scaling and companion following extended to Tidefall Island and Mistral Isle full settlement interiors, precise dock angles, building clusters, residual legendary island sites, coastal routes, and all prior landmarks. Eclipse Arena rematch notes for endgame island zones, residual sites, and residual legendary interruptions, with following companions enabled near all refined landmarks including dock plank orientations and island building clusters.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
