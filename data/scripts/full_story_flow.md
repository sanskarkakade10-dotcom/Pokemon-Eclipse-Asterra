# Full Story Flow — Pokémon Eclipse: Asterra (v19.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v18.0 retained through Frostpeak multi-peak snow gradients, Snowcrest Cave full chambers, Glacier Pass ice bridges, Ice/Rock/Flying Aces, residual Rayquaza, Sunspire Desert dunes, Desert Ruins multi-level, Ground/Rock Aces, Azure Marshes boardwalks, Emerald Grove ponds, Water/Grass Aces, Celestia Highlands temple multi-level approaches, residual Celebi chambers, Psychic/Fairy Aces, Black Eclipse vortex, islands, mountains, deserts, etc.]

## Tidefall Island and Mistral Isle full settlement interiors, precise dock angles, more Water/Flying Aces, coastal islets (v19.0)

### Tidefall Island — competitive Nova race stubs
```
TidefallIsland_EventScript_FullSettlementRaceV190::
	lockall
	msgbox TidefallIsland_Text_DockAnglesBuildingClusters, MSGBOX_DEFAULT
	msgbox TidefallIsland_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDEFALL_RACE
	releaseall
	end

TidefallIsland_Text_NovaCompetitiveOnly:
	.string "Tidefall Island full settlement interiors with precise dock plank angles and building clusters.\n"
	.string "Southwest dock orientations. Residual sites nearby. Route 5 approaches.\n"
	.string "Race the island. No help.$"
```
Locked to exact pixel-map Tidefall Island southwest dock, full settlement interiors, precise plank angles, building clusters, and coastal connections.

### Mistral Isle — competitive Nova race stubs
```
MistralIsle_EventScript_FullSettlementRaceV190::
	lockall
	msgbox MistralIsle_Text_IsolatedDockClusters, MSGBOX_DEFAULT
	msgbox MistralIsle_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_MISTRAL_RACE
	releaseall
	end

MistralIsle_Text_NovaCompetitiveOnly:
	.string "Mistral Isle isolated southeast dock and full settlement interiors with building clusters.\n"
	.string "Precise dock orientations. No guidance from mainland.\n"
	.string "Race the isle. No help.$"
```
Locked to exact pixel-map Mistral Isle isolated southeast dock, full settlement interiors, building clusters, and coastal approaches.

### Additional specialized Gen 1-9 NPC Aces (v19.0)
- Water Ace near Tidefall Island docks and Mistral Isle settlements (Swampert, Empoleon, Greninja, Inteleon)
- Flying Ace near island coasts and coastal islets (Staraptor, Corviknight, Talonflame, Noivern)
- Additional Water/Flying mix near residual site edges on islands and Route 5/7 coastal approaches

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, temple tiers, vortex gradients, castle interiors, island interiors, coastal islets, northern mountain edges, cave interiors, marshes, groves, desert dunes, ruins interiors, peak summits, ice bridges, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v19.0)
Intensity scaling and companion following extended to Tidefall Island full settlement interiors (precise dock plank angles, building clusters), Mistral Isle isolated docks and settlement interiors, coastal islets near Route 3/7 and Emerald Grove edges, residual legendary full chambers, Frostpeak multi-peak snow gradients, Snowcrest Cave full multi-chamber ice formations and depths, Glacier Pass ice bridges and snow gradients, residual Rayquaza peak summits, Sunspire Desert dunes, Desert Ruins multi-level interiors, Azure Marshes boardwalks, Emerald Grove ponds, Celestia temple tiers, Black Eclipse vortex particle fields, and all route edges. Eclipse Arena rematch notes for island settlements, coastal islets, mountain peaks, cave chambers, ice bridges, desert, ruins, and residual sites, with following companions enabled near all refined landmarks including island docks, coastal islets, peak summits, cave depths, ice bridges, dunes, ruins floors, boardwalks, ponds, temple tiers, lake centers, and vortex particle fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
