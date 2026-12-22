# Full Story Flow — Pokémon Eclipse: Asterra (v14.9)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v14.8 retained through Verdant Forest lake, Route 8/9/10 edges, gym interiors, more Aces.]

## Glacier Pass ice bridges, Snowcrest Cave full chambers, Desert Ruins multi-level, additional Aces (v14.9)

### Glacier Pass — full ice bridge network competitive Nova race
```
GlacierPass_EventScript_IceBridgeRaceV149::
	lockall
	msgbox GlacierPass_Text_IceBridges, MSGBOX_DEFAULT
	msgbox GlacierPass_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_GLACIER_ICE_BRIDGE_RACE
	releaseall
	end

GlacierPass_Text_NovaCompetitiveOnly:
	.string "Glacier Pass ice bridges.\n"
	.string "Snow gradients between Iceveil and Stormpeak.\n"
	.string "Race me the full pass. No help. Beat me.$"
```
Locked to Glacier Pass ice bridges, snow gradients, and the corridor linking Iceveil Town to Stormpeak City on the official pixel map.

### Snowcrest Cave — full multi-chamber competitive Nova race
```
SnowcrestCave_EventScript_ChamberRaceV149::
	lockall
	msgbox SnowcrestCave_Text_Chambers, MSGBOX_DEFAULT
	msgbox SnowcrestCave_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SNOWCREST_CHAMBER_RACE
	releaseall
	end

SnowcrestCave_Text_NovaCompetitiveOnly:
	.string "Snowcrest Cave full chambers.\n"
	.string "Ice formations and depths under Frostpeak.\n"
	.string "Race me the depths. No support. Prove it.$"
```
Locked to Snowcrest Cave multi-chamber ice formations and the Frostpeak foothills entrance on the official pixel map.

### Desert Ruins — multi-level temple competitive Nova race
```
DesertRuins_EventScript_TempleRaceV149::
	lockall
	msgbox DesertRuins_Text_Temple, MSGBOX_DEFAULT
	msgbox DesertRuins_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_DESERT_RUINS_TEMPLE_RACE
	releaseall
	end

DesertRuins_Text_NovaCompetitiveOnly:
	.string "Desert Ruins multi-level temple.\n"
	.string "Dune approaches and lowest floors.\n"
	.string "Race me the ruins. No help. Beat me.$"
```
Locked to Desert Ruins multi-level temple interiors, surrounding dunes, and Mirage Town edge approaches on the official pixel map.

### Additional specialized Gen 1-9 NPC Aces (v14.9)
- Ice Ace near Glacier Pass ice bridges (Weavile, Baxcalibur, Cetitan)
- Rock Ace near Snowcrest Cave entrance and Frostpeak foothills (Tyranitar, Lycanroc, Garganacl)
- Dragon Ace near Desert Ruins lowest levels (Garchomp, Dragapult, Baxcalibur)
- Poison Ace near Azure Marshes boardwalk network (Toxapex, Salazzle, Clodsire)
- Fairy Ace near Celestia Highlands temple stairs (Gardevoir, Hatterene, Flutter Mane)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, Glacier Pass, Snowcrest Cave, Desert Ruins, and gym interiors: no guidance or support.

### Residual legendary site refinements (v14.9)
- Celebi: Crystalwood lake depths and northern perimeter boardwalk densities.
- Rayquaza: Frostpeak multi-peak snow pixel gradients, distinct peak shapes, and Glacier Pass approaches.
- Darkrai: Duskwood lake center path densities and full edge paths.
- Giratina: Black Eclipse inner vortex particle layers and castle throne room details.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Journey-inspired QoL deepening (v14.9)
Intensity scaling and companion following extended to Glacier Pass ice bridges, Snowcrest Cave full chambers, Desert Ruins multi-level interiors, and remaining route edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including ice bridges, cave depths, and temple floors.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
