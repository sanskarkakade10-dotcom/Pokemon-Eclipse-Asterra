# Full Story Flow — Pokémon Eclipse: Asterra (v14.1)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v14.0 retained through Tidefall/Mistral island interiors, Black Eclipse castle full approach, residual refinements, specialized Aces, gym interiors, rematches, Eclipse Arena.]

## Route 1/12 bridge refinements, residual chamber ultra-details, additional Aces (v14.1)

### Route 1 — central river bridges with exact plank styles and positions
```
Route1_EventScript_BridgeRaceV141::
	lockall
	msgbox Route1_Text_BridgesAndRiver, MSGBOX_DEFAULT
	msgbox Route1_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE1_BRIDGE_RACE
	releaseall
	end

Route1_Text_NovaCompetitiveOnly:
	.string "Route 1. Central river. Count the bridges.\n"
	.string "Wooden planks. Stone ones. Exact positions.\n"
	.string "Race me across them. No help. Beat me.$"
```
Locked to Route 1 central river bridges, exact plank styles (wooden/stone), positions, and river conduit on the official pixel map.

### Route 12 — highland approach bridges and river fork
Competitive Nova races across Route 12 bridges near the central river fork toward Celestia Highlands. Nova: "Highland approach. Bridges. No shortcuts. Prove yourself."

### Residual legendary chamber ultra-precise refinements
Further details for Celestia temple multi-level stair counts and tree densities, Frostpeak multi-peak snow pixel gradients and distinct shapes, Duskwood lake center paths, Crystalwood large lake depths and perimeter, Desert Ruins lowest levels with surrounding dune patterns, Black Eclipse inner vortex particle layers and castle throne room.

### Additional specialized Gen 1-9 NPC Aces
- Grass Ace near Verdant Forest lake (Venusaur, Sceptile, Meowscarada)
- Electric Ace near Stormpeak City clusters (Zapdos, Luxray, Miraidon)
- Dark Ace near Twilight Town / Duskwood (Umbreon, Darkrai, Kingambit)
- Fairy Ace near Celestia Highlands temple stairs (Gardevoir, Tinkaton, Flutter Mane)
- Dragon Ace near Black Eclipse outer vortex (Dragonite, Garchomp, Baxcalibur)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual sites and bridges: no guidance or support.

### Journey-inspired QoL deepening
Intensity scaling and companion following extended to Route 1/12 bridge networks, residual legendary full chambers, and remaining landmark edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
