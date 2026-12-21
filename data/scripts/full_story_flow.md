# Full Story Flow — Pokémon Eclipse: Asterra (v13.4)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v13.3 retained through residual chambers, island interiors, rematches, Eclipse Arena, mid-game highlights, Route 5 edges, gym interiors, and specialized Aces.]

## Route 1 central river bridges and residual refinements (v13.4)

### Route 1 — central river bridges competitive Nova race
```
Route1_EventScript_CentralBridgesV13_4::
	lockall
	msgbox Route1_Text_BridgePlankStyles, MSGBOX_DEFAULT
	msgbox Route1_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE1_BRIDGE_RACE
	releaseall
	end

Route1_Text_NovaCompetitiveOnly:
	.string "Central river bridges. Wooden and stone\n"
	.string "planks. Exact positions. I race you here.\n"
	.string "No guidance. Pure competition.$"
```
Locked to multiple bridges across the central river conduit visible on the official pixel map.

### Residual legendary chambers — ultra-precise refinements
- Celestia temple: exact stair counts per tier, surrounding highland tree density clusters.
- Frostpeak: snow pixel gradient variations across distinct peak shapes.
- Duskwood / Crystalwood: lake center / depth coordinates matching pixel art boardwalks.
- Desert Ruins: lowest level multi-room layouts and surrounding dune patterns.
- Black Eclipse: throne room + inner vortex particle density layers and outer-to-inner gradient.

Competitive Nova interruptions: "Exact stair count. I won't count for you." "Snow gradients. Beat me first."

### Additional specialized Gen 1-9 NPC Aces
- Water Ace near Azure Marshes boardwalks (Swampert, Empoleon, Quaquaval)
- Grass Ace in Verdant Forest lake area (Venusaur, Sceptile, Meowscarada)
- Flying Ace near Seabreeze lighthouse (Pidgeot, Staraptor, Corviknight)
- Ground Ace in Sunspire Desert dunes (Hippowdon, Excadrill, Great Tusk)
- Steel Ace near Harbor docks (Metagross, Aegislash, Tinkaton)

All teams mix Gen 1-9; levels scaled; independent of the player.

### Journey-inspired QoL deepening
Intensity scaling and companion following extended to Route 1 bridges, residual site edges, and island dock interiors. Eclipse Arena rematch notes for gyms and E4.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
