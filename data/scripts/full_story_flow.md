# Full Story Flow — Pokémon Eclipse: Asterra (v17.5)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v17.4 retained through Frostpeak multi-peak, Snowcrest Cave full chambers, Glacier Pass ice bridges, Desert Ruins multi-level, Sunspire dunes, residual chambers, island interiors, Journey QoL deepening.]

## Tidefall/Mistral island settlement interiors, coastal islets, more specialized Aces (v17.5)

### Tidefall Island and Mistral Isle — competitive Nova race stubs
```
Tidefall_EventScript_IslandInteriorRaceV175::
	lockall
	msgbox Tidefall_Text_IslandInterior, MSGBOX_DEFAULT
	msgbox Tidefall_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDEFALL_ISLAND_INTERIOR_RACE
	releaseall
	end

Tidefall_Text_NovaCompetitiveOnly:
	.string "Tidefall Island settlement interiors with precise dock angles and building clusters.\n"
	.string "Mistral Isle docks and small settlement layouts.\n"
	.string "Coastal islets near Route 7 and Route 3. Race the islands. No help.$"
```
Locked to exact pixel-map Tidefall Island dock orientations, building clusters and settlement interiors, Mistral Isle docks and small buildings, small coastal islets near Route 7 southern path and Route 3 Harbor approaches, and Route 5/7 coastal edges.

### Additional specialized Gen 1-9 NPC Aces (v17.5)
- Water Ace near Tidefall/Mistral docks and coastal islets (Gyarados, Swampert, Dondozo)
- Flying Ace near island approaches / Route 7 islets (Pelipper, Corviknight, Kilowattrel)
- Normal Ace near island settlement interiors (Tauros, Ursaring, Maushold)
- Additional Water/Flying mix near Harbor City docks and Seabreeze lighthouse approaches

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, island interiors, coastal islets, northern mountain edges, cave interiors, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v17.5)
Intensity scaling and companion following extended to Tidefall/Mistral expanded island interiors (precise dock angles, building clusters), coastal islets near Route 3/7, residual legendary full chambers, Frostpeak multi-peak summits, Snowcrest Cave full chambers, Glacier Pass ice bridges, Desert Ruins multi-level, Sunspire dunes, and all route edges. Eclipse Arena rematch notes for island and coastal sites, with following companions enabled near all refined landmarks including temple tiers, peak summits, lake centers, island docks, coastal islets, desert dunes, and ice bridges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
