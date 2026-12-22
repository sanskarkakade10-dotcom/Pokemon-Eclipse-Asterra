# Full Story Flow — Pokémon Eclipse: Asterra (v15.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v14.9 retained through Glacier Pass, Snowcrest Cave, Desert Ruins, more Aces.]

## Tidefall/Mistral full settlement interiors, Route 1 bridges, Celestia multi-level, residual refinements, additional Aces (v15.0)

### Tidefall Island — full settlement interior competitive Nova race
```
TidefallIsland_EventScript_SettlementRaceV150::
	lockall
	msgbox TidefallIsland_Text_Settlement, MSGBOX_DEFAULT
	msgbox TidefallIsland_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDEFALL_SETTLEMENT_RACE
	releaseall
	end

TidefallIsland_Text_NovaCompetitiveOnly:
	.string "Tidefall Island full settlement.\n"
	.string "Precise dock plank angles and building clusters.\n"
	.string "Race me the island. No help. Beat me.$"
```
Locked to Tidefall Island southwest dock, settlement interiors, and small coastal building counts on the official pixel map.

### Mistral Isle — full isolated settlement competitive Nova race
```
MistralIsle_EventScript_SettlementRaceV150::
	lockall
	msgbox MistralIsle_Text_Settlement, MSGBOX_DEFAULT
	msgbox MistralIsle_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_MISTRAL_SETTLEMENT_RACE
	releaseall
	end

MistralIsle_Text_NovaCompetitiveOnly:
	.string "Mistral Isle isolated settlement.\n"
	.string "Southeast dock angles and building clusters.\n"
	.string "Race me the isle. No support. Prove it.$"
```
Locked to Mistral Isle isolated southeast dock and settlement interiors on the official pixel map.

### Route 1 — central river bridges competitive Nova race
```
Route1_EventScript_BridgeRaceV150::
	lockall
	msgbox Route1_Text_Bridges, MSGBOX_DEFAULT
	msgbox Route1_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE1_BRIDGE_RACE
	releaseall
	end

Route1_Text_NovaCompetitiveOnly:
	.string "Route 1 central river bridges.\n"
	.string "Multiple wooden and stone crossings south of Eclipse Haven.\n"
	.string "Race me the bridges. No help. Beat me.$"
```
Locked to Route 1 multiple distinct river bridges with wooden and stone plank styles south of Eclipse Haven on the official pixel map.

### Celestia Highlands — multi-level temple approaches competitive Nova race
```
CelestiaHighlands_EventScript_TempleApproachRaceV150::
	lockall
	msgbox CelestiaHighlands_Text_Temple, MSGBOX_DEFAULT
	msgbox CelestiaHighlands_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_CELESTIA_TEMPLE_APPROACH_RACE
	releaseall
	end

CelestiaHighlands_Text_NovaCompetitiveOnly:
	.string "Celestia multi-level temple approaches.\n"
	.string "Exact stair counts and dense highland trees.\n"
	.string "Race me the stairs. No support. Prove it.$"
```
Locked to Celestia Highlands multi-tier temple stairs, surrounding dense trees, and Gym 3 exterior matching on the official pixel map.

### Additional specialized Gen 1-9 NPC Aces (v15.0)
- Water Ace near Tidefall Island docks and settlement (Gyarados, Swampert, Dondozo)
- Flying Ace near Mistral Isle isolated docks (Staraptor, Corviknight, Kilowattrel)
- Psychic Ace near Celestia temple multi-level stairs (Alakazam, Gardevoir, Indeedee)
- Grass Ace near Verdant Forest lake boardwalks (Venusaur, Rillaboom, Meowscarada)
- Electric Ace near Stormpeak City building clusters (Electivire, Magnezone, Miraidon)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, islands, Route 1 bridges, Celestia approaches, and gym interiors: no guidance or support.

### Residual legendary site refinements (v15.0)
- Celebi: Crystalwood lake depths with refined boardwalk densities and northern perimeter paths.
- Rayquaza: Frostpeak multi-peak snow pixel gradients and distinct peak shapes with Glacier Pass ice bridge approaches.
- Darkrai: Duskwood lake center path densities and full edge paths to Twilight.
- Giratina: Black Eclipse inner vortex particle layers and castle throne room + courtyard details.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Journey-inspired QoL deepening (v15.0)
Intensity scaling and companion following extended to Tidefall/Mistral full settlement interiors, Route 1 central river bridges, Celestia multi-level temple approaches, and remaining residual chambers. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including island docks, river bridges, and temple stairs.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
