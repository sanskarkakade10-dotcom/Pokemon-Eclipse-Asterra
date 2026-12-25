# Full Story Flow — Pokémon Eclipse: Asterra (v17.8)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v17.7 retained through Celestia Highlands temple multi-level approaches, residual Celebi chambers, Psychic/Fairy Aces, Black Eclipse vortex, islands, mountains, deserts, etc.]

## Azure Marshes boardwalks, Emerald Grove ponds, more specialized Aces (v17.8)

### Azure Marshes — competitive Nova race stubs
```
AzureMarshes_EventScript_BoardwalkRaceV178::
	lockall
	msgbox AzureMarshes_Text_BoardwalkNetwork, MSGBOX_DEFAULT
	msgbox AzureMarshes_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_AZURE_MARSHES_RACE
	releaseall
	end

AzureMarshes_Text_NovaCompetitiveOnly:
	.string "Azure Marshes full boardwalk network and water channels.\n"
	.string "Small bridges, dense marsh vegetation. Route 19 coastal edge.\n"
	.string "Race the boardwalks. No help.$"
```
Locked to exact pixel-map Azure Marshes boardwalks, water channels, small bridges, surrounding tree/marsh density, and Route 19 approaches.

### Emerald Grove — competitive Nova race stubs
```
EmeraldGrove_EventScript_PondRaceV178::
	lockall
	msgbox EmeraldGrove_Text_PondNetwork, MSGBOX_DEFAULT
	msgbox EmeraldGrove_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_EMERALD_GROVE_RACE
	releaseall
	end

EmeraldGrove_Text_NovaCompetitiveOnly:
	.string "Emerald Grove southern ponds with small bridges and path curvatures.\n"
	.string "Dense green coverage. Route 6/7 approaches.\n"
	.string "Race the ponds. No help.$"
```
Locked to exact pixel-map Emerald Grove pond network, small bridges, dense tree coverage, southern coastal paths, and Route 6/7 edges.

### Additional specialized Gen 1-9 NPC Aces (v17.8)
- Water Ace near Azure Marshes boardwalks and Route 19 (Swampert, Empoleon, Quagsire, Wishiwashi)
- Grass Ace near Emerald Grove ponds and Route 6/7 (Venusaur, Sceptile, Decidueye, Meowscarada)
- Additional Water/Grass mix near coastal edges and marsh/grove transitions

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, temple tiers, vortex gradients, castle interiors, island interiors, coastal islets, northern mountain edges, cave interiors, marshes, groves, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v17.8)
Intensity scaling and companion following extended to Azure Marshes full boardwalk network (bridge counts, water channel densities), Emerald Grove pond network (small bridge styles, tree density pixel clusters), residual legendary full chambers, Frostpeak multi-peak summits, Snowcrest Cave full chambers, Glacier Pass ice bridges, Desert Ruins multi-level, Sunspire dunes, Tidefall/Mistral island interiors, coastal islets, Celestia temple tiers, Black Eclipse vortex particle fields, and all route edges. Eclipse Arena rematch notes for marshes, groves, and residual sites, with following companions enabled near all refined landmarks including boardwalks, ponds, temple tiers, peak summits, lake centers, island docks, coastal islets, desert dunes, ice bridges, and vortex particle fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
