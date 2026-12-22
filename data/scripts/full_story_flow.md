# Full Story Flow — Pokémon Eclipse: Asterra (v15.4)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v15.3 retained through Seabreeze lighthouse/coast, Aurora forests, Azure Marshes, Route 2 river fork, coastal islets, gym interiors, residual edges.]

## Route 4 desert approaches, Emerald Grove pond network, residual chambers refinements, additional Aces (v15.4)

### Route 4 — Sunspire Desert western approaches competitive Nova race
```
Route4_EventScript_DesertApproachesRaceV154::
	lockall
	msgbox Route4_Text_Desert, MSGBOX_DEFAULT
	msgbox Route4_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE4_DESERT_RACE
	releaseall
	end

Route4_Text_NovaCompetitiveOnly:
	.string "Route 4 desert approaches.\n"
	.string "Sunspire Desert western edge near Mirage Town.\n"
	.string "Race me the dunes. No help. Beat me.$"
```
Locked to Route 4 western desert approaches near Mirage Town and Desert Ruins on the official pixel map.

### Emerald Grove — full southern pond network competitive Nova race
```
EmeraldGrove_EventScript_PondNetworkRaceV154::
	lockall
	msgbox EmeraldGrove_Text_Ponds, MSGBOX_DEFAULT
	msgbox EmeraldGrove_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_EMERALD_PONDS_RACE
	releaseall
	end

EmeraldGrove_Text_NovaCompetitiveOnly:
	.string "Emerald Grove southern pond network.\n"
	.string "Small bridges, dense tree coverage, Route 6 approaches.\n"
	.string "Race me the ponds. No support.$"
```
Locked to Emerald Grove full southern pond network with small bridges and dense tree coverage on the official pixel map.

### Residual legendary chamber refinements (v15.4)
- Celebi: Crystalwood lake depths and northern boardwalk perimeter.
- Rayquaza: Frostpeak multi-peak summits with snow pixel gradients.
- Darkrai: Duskwood lake center and full edge paths.
- Giratina: Black Eclipse castle throne room + inner vortex layers.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v15.4)
- Ground Ace near Route 4 desert approaches / Sunspire dunes (Golem, Excadrill, Great Tusk)
- Grass Ace near Emerald Grove pond network (Venusaur, Sceptile, Meowscarada)
- Rock Ace near Desert Ruins multi-level approaches (Onix, Tyranitar, Garganacl)
- Ice Ace near Glacier Pass ice bridges (Cloyster, Baxcalibur, Chien-Pao)
- Ghost Ace near Duskwood lake center (Gengar, Chandelure, Flutter Mane)
- Dragon Ace near residual summits (Dragonite, Garchomp, Miraidon)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, desert edges, and pond networks: no guidance or support.

### Journey-inspired QoL deepening (v15.4)
Intensity scaling and companion following extended to Route 4 desert approaches, Emerald Grove pond network, residual legendary full chambers, and remaining route edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including desert dunes, pond bridges, and chamber interiors.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
