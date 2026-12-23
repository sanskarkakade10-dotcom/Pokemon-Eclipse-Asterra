# Full Story Flow — Pokémon Eclipse: Asterra (v15.8)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v15.7 retained through Route 8/9/10 Crystalwood/Azure refinements, residual chambers.]

## Route 11/13/15 coastal and mountain refinements, residual chamber details, additional Aces (v15.8)

### Route 11 — Seabreeze coast / lighthouse competitive Nova race
```
Route11_EventScript_SeabreezeCoastRaceV158::
	lockall
	msgbox Route11_Text_SeabreezeCoast, MSGBOX_DEFAULT
	msgbox Route11_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE11_SEABREEZE_RACE
	releaseall
	end

Route11_Text_NovaCompetitiveOnly:
	.string "Route 11 Seabreeze coast.\n"
	.string "Lighthouse, coastal path, west forest edges.\n"
	.string "Race me the coast. No help. Beat me.$"
```
Locked to Route 11 Seabreeze City lighthouse and coastal building approaches on the official pixel map.

### Route 13 — Crystalwood/Glacier edge competitive Nova race
```
Route13_EventScript_CrystalwoodGlacierRaceV158::
	lockall
	msgbox Route13_Text_CrystalwoodGlacier, MSGBOX_DEFAULT
	msgbox Route13_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE13_CRYSTALWOOD_RACE
	releaseall
	end

Route13_Text_NovaCompetitiveOnly:
	.string "Route 13 Crystalwood northern / Glacier Pass edge.\n"
	.string "Forest to ice bridge approaches, snow gradients start.\n"
	.string "Race me the edge. No support.$"
```
Locked to Route 13 Crystalwood/Glacier Pass edge on the official pixel map.

### Route 15 — Frostpeak foothills / Snowcrest Cave competitive Nova race
```
Route15_EventScript_FrostpeakFoothillsRaceV158::
	lockall
	msgbox Route15_Text_FrostpeakFoothills, MSGBOX_DEFAULT
	msgbox Route15_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE15_FROSTPEAK_RACE
	releaseall
	end

Route15_Text_NovaCompetitiveOnly:
	.string "Route 15 Frostpeak foothills.\n"
	.string "Snowcrest Cave entrance, multi-peak approaches.\n"
	.string "Race me the mountains. No guidance.$"
```
Locked to Route 15 Snowcrest Cave / Frostpeak foothills on the official pixel map.

### Residual legendary chamber refinements (v15.8)
- Celebi: Crystalwood lake depths with refined northern perimeter and boardwalk densities.
- Rayquaza: Frostpeak multi-peak summits with exact snow pixel gradients, distinct peak shapes, and foothill approaches.
- Darkrai: Duskwood lake center and full edge paths with dusk-palette building orientations.
- Giratina: Black Eclipse castle throne room + inner vortex layers with particle density transitions and outer field gradients.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v15.8)
- Grass Ace near Verdant Forest / Route 11 edges (Venusaur, Sceptile, Meowscarada)
- Water Ace near Azure Marshes / Seabreeze coast (Blastoise, Empoleon, Quaquaval)
- Fire Ace near Aurora / Route 14 warm roofs (Charizard, Infernape, Skeledirge)
- Flying Ace near Celestia Highlands (Pidgeot, Staraptor, Corviknight)
- Bug Ace near Emerald Grove ponds (Scizor, Volcarona, Lokix)
- Fairy Ace near Twilight Town paths (Gardevoir, Tinkaton, Flutter Mane)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, Route 11/13/15 approaches, and coastal/mountain edges: no guidance or support.

### Journey-inspired QoL deepening (v15.8)
Intensity scaling and companion following extended to Route 11 Seabreeze coast, Route 13 Crystalwood/Glacier edge, Route 15 Frostpeak foothills, residual legendary full chambers, and remaining coastal/mountain route edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including lighthouses, ice bridges, snow gradients, and vortex outer fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
