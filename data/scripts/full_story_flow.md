# Full Story Flow — Pokémon Eclipse: Asterra (v14.7)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v14.6 retained through Crystalwood lake, Azure boardwalks, Glacier ice bridges, more Aces.]

## Black Eclipse Zone full vortex gradient and castle courtyard, Emerald Grove pond network, Route 19 full coastal path, Tidefall/Mistral further interiors (v14.7)

### Black Eclipse Zone — outer-to-inner vortex gradient and castle courtyard competitive Nova race
```
BlackEclipse_EventScript_VortexCastleRaceV147::
	lockall
	msgbox BlackEclipse_Text_Vortex, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_VORTEX_RACE
	releaseall
	end

BlackEclipse_Text_NovaCompetitiveOnly:
	.string "Black Eclipse outer-to-inner vortex.\n"
	.string "Particle density layers and multi-tower castle courtyard.\n"
	.string "Race me through it. No help. Beat me.$"
```
Locked to Black Eclipse Zone extensive purple vortex field, gradient layers from outer field to inner ring, multi-towered castle, and courtyard on the official pixel map.

### Emerald Grove — full southern pond network competitive Nova race
```
EmeraldGrove_EventScript_PondNetworkRaceV147::
	lockall
	msgbox EmeraldGrove_Text_Ponds, MSGBOX_DEFAULT
	msgbox EmeraldGrove_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_EMERALD_POND_RACE
	releaseall
	end

EmeraldGrove_Text_NovaCompetitiveOnly:
	.string "Emerald Grove southern pond network.\n"
	.string "Small bridges, dense tree coverage, path curvatures.\n"
	.string "Race me around them. No support. Prove it.$"
```
Locked to Emerald Grove southern green ponds, small bridges, dense tree clusters, and path curvatures on the official pixel map.

### Route 19 — full coastal path from Twilight to Harbor competitive Nova race
```
Route19_EventScript_CoastalRaceV147::
	lockall
	msgbox Route19_Text_Coastal, MSGBOX_DEFAULT
	msgbox Route19_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE19_COASTAL_RACE
	releaseall
	end

Route19_Text_NovaCompetitiveOnly:
	.string "Route 19 full coastal path.\n"
	.string "Lighthouses, docks, boardwalks linking Twilight, Azure, Harbor.\n"
	.string "Race me the length. No help. Beat me.$"
```
Locked to Route 19 full coastal path with lighthouse, dock, and boardwalk details linking Twilight Town, Azure Marshes, and Harbor City on the official pixel map.

### Tidefall Island / Mistral Isle — expanded settlement interiors with precise dock angles
```
Tidefall_EventScript_SettlementRaceV147::
	lockall
	msgbox Tidefall_Text_Docks, MSGBOX_DEFAULT
	msgbox Tidefall_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDEFALL_SETTLEMENT_RACE
	releaseall
	end

Tidefall_Text_NovaCompetitiveOnly:
	.string "Tidefall and Mistral island settlements.\n"
	.string "Precise dock plank angles and building clusters.\n"
	.string "Race me through the interiors. No support. Prove it.$"
```
Locked to Tidefall Island and Mistral Isle settlement interiors, precise dock angles, and building clusters on the official pixel map.

### Additional specialized Gen 1-9 NPC Aces
- Dragon Ace near Black Eclipse castle courtyard (Dragonite, Garchomp, Miraidon)
- Fire Ace near Aurora City warm roofs (Charizard, Blaziken, Skeledirge)
- Poison Ace near Azure Marshes edges (Gengar, Toxapex, Clodsire)
- Fairy Ace near Celestia Highlands temple stairs (Gardevoir, Tinkaton, Flutter Mane)
- Ghost Ace near Duskwood lake center (Gengar, Dragapult, Ceruledge)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, Black Eclipse vortex/castle, Emerald ponds, Route 19 coastal, island interiors: no guidance or support.

### Residual legendary site refinements
- Celebi: further inner chamber stair counts and temple tier details.
- Rayquaza: refined snow pixel gradients on multi-peak summits.
- Darkrai: lake center path densities and boardwalk-adjacent edges.
- Giratina: outer-to-inner vortex particle density transitions and castle throne room.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Journey-inspired QoL deepening
Intensity scaling and companion following extended to Black Eclipse vortex gradient and castle courtyard, Emerald Grove full pond network, Route 19 full coastal path, and Tidefall/Mistral island settlement interiors. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including vortex, ponds, coastal paths, and islands.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
