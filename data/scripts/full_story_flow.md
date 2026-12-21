# Full Story Flow — Pokémon Eclipse: Asterra (v14.2)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v14.1 retained through Route 1/12 bridge refinements, residual chamber ultra-details, additional Aces, island interiors, specialized NPCs, rematches, Eclipse Arena.]

## Emerald Grove pond network, Route 19 coastal path refinements, additional Aces (v14.2)

### Emerald Grove — full southern pond network with small bridges and path curvatures
```
EmeraldGrove_EventScript_PondRaceV142::
	lockall
	msgbox EmeraldGrove_Text_PondsAndBridges, MSGBOX_DEFAULT
	msgbox EmeraldGrove_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_EMERALD_GROVE_POND_RACE
	releaseall
	end

EmeraldGrove_Text_NovaCompetitiveOnly:
	.string "Emerald Grove. Southern ponds. Small bridges.\n"
	.string "Path curvatures through the green. Dense trees.\n"
	.string "Race me around them. No help. Beat me.$"
```
Locked to Emerald Grove southern green ponds, small bridges, dense tree coverage, and path curvatures on the official pixel map.

### Route 19 — full coastal path from Twilight Town to Azure Marshes to Harbor City
Competitive Nova races along Route 19 coastal path with lighthouse, dock, and boardwalk details. Nova: "Coastal path. Lighthouses. Docks. No shortcuts. Prove yourself."

### Additional specialized Gen 1-9 NPC Aces
- Water Ace near Azure Marshes boardwalks (Blastoise, Empoleon, Quaquaval)
- Ground Ace near Sunspire Desert dunes (Golem, Excadrill, Great Tusk)
- Bug Ace near Verdant Forest edges (Butterfree, Volcarona, Lokix)
- Poison Ace near Duskwood lake edge (Muk, Toxapex, Glimmora)
- Normal Ace near Aster Haven outskirts (Snorlax, Slaking, Ursaluna)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual sites and coastal paths: no guidance or support.

### Journey-inspired QoL deepening
Intensity scaling and companion following extended to Emerald Grove pond network, Route 19 full coastal path, and remaining landmark edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
