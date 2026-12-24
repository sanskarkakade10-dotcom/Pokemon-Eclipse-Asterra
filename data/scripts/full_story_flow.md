# Full Story Flow — Pokémon Eclipse: Asterra (v16.7)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v16.4 retained through Tidefall/Mistral interiors, Route 5/7 coastal desert edges, Fairy/Ghost/Dragon Aces, residual refinements.]

## Snowcrest Cave full chambers, Glacier Pass ice bridges, Ice/Rock/Flying Aces, residual refinements (v16.7)

### Snowcrest Cave — multi-chamber ice formations competitive Nova race
```
Snowcrest_EventScript_ChambersRaceV165::
	lockall
	msgbox Snowcrest_Text_Chambers, MSGBOX_DEFAULT
	msgbox Snowcrest_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SNOWCREST_CHAMBERS_RACE
	releaseall
	end

Snowcrest_Text_NovaCompetitiveOnly:
	.string "Snowcrest Cave full multi-chamber ice formations.\n"
	.string "Entrance depths, ice bridges, Frostpeak foothill connections.\n"
	.string "Race me the chambers. No help. Beat me.$"
```
Locked to Snowcrest Cave entrance and depths on the official pixel map.

### Glacier Pass — ice bridges and snow gradients competitive Nova race
```
Glacier_EventScript_IceBridgesRaceV165::
	lockall
	msgbox Glacier_Text_IceBridges, MSGBOX_DEFAULT
	msgbox Glacier_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_GLACIER_BRIDGES_RACE
	releaseall
	end

Glacier_Text_NovaCompetitiveOnly:
	.string "Glacier Pass ice bridges and snow gradients.\n"
	.string "Connections between Iceveil Town and Stormpeak City.\n"
	.string "Race me the pass. No support.$"
```
Locked to Glacier Pass ice bridges on the official pixel map.

### Residual legendary chamber refinements (v16.7)
- Celebi: Crystalwood lake depths with refined boardwalk densities.
- Rayquaza: Frostpeak multi-peak summits with exact snow pixel gradients and Snowcrest Cave chamber links.
- Darkrai: Duskwood lake center with dusk-palette path orientations.
- Giratina: Black Eclipse castle throne room + inner vortex particle density layers.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v16.7)
- Ice Ace near Snowcrest Cave / Frostpeak foothills (Froslass, Baxcalibur, Cetitan)
- Rock Ace near Glacier Pass / Route 15 (Tyranitar, Garganacl, Kleavor)
- Flying Ace near Stormpeak City approaches (Staraptor, Corviknight, Kilowattrel)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, cave interiors, ice bridges, island docks, coastal edges, and vortex fields: no guidance or support.

### Journey-inspired QoL deepening (v16.7)
Intensity scaling and companion following extended to Snowcrest Cave full chambers, Glacier Pass ice bridges, residual legendary full chambers with refined stair counts / snow gradients / vortex layers / lake centers, and remaining mountain route edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including ice caves, snow gradients, dock angles, and vortex outer fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.

## Black Eclipse Zone full vortex/castle, Elite Four complete, more Aces, residual expansions (v16.7)

### Black Eclipse Zone — outer-to-inner vortex gradient and castle courtyard competitive Nova race
```
BlackEclipse_EventScript_VortexCastleRaceV166::
	lockall
	msgbox BlackEclipse_Text_VortexCastle, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_VORTEX_RACE
	releaseall
	end

BlackEclipse_Text_NovaCompetitiveOnly:
	.string "Black Eclipse outer-to-inner vortex gradient.\\n"
	.string "Purple particle density layers to castle courtyard and throne.\\n"
	.string "Race me the zone. No help from me.$"
```
Locked to the purple vortex field and castle on the official pixel map.

### Elite Four complete pret-style stubs (v16.7)
Resonance (Mega-themed), Amplification (Dynamax), Catalyst (Z-Move), Eclipse Core — full teams Gen 1-9, competitive Nova commentary only, no support.

### Additional specialized Gen 1-9 NPC Aces (v16.7)
- Dragon Ace near Black Eclipse castle (Dragonite, Garchomp, Miraidon)
- Ghost Ace near Duskwood lake (Gengar, Mimikyu, Polteageist)
- Steel Ace near Harbor docks (Metagross, Corviknight, Tinkaton)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, vortex fields, castle approaches, and all major landmarks: no guidance or support.

### Residual legendary chamber expansions (v16.7)
- Celebi: Crystalwood lake depths full boardwalk network.
- Rayquaza: Frostpeak multi-peak summits with exact snow gradients.
- Darkrai: Duskwood lake center dusk paths.
- Giratina: Black Eclipse castle throne room + inner vortex layers.

### Journey-inspired QoL deepening (v16.7)
Intensity scaling and companion following extended to Black Eclipse full vortex and castle, all Elite Four chambers, residual full sites, and remaining coastal/island edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including vortex, castle, docks, and forests.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.

## Emerald Grove full pond network, Route 6/7 coastal approaches, more Aces, residual refinements (v16.7)

### Emerald Grove — southern green grove ponds and small bridges competitive Nova race
```
Emerald_EventScript_PondNetworkRaceV167::
	lockall
	msgbox Emerald_Text_PondNetwork, MSGBOX_DEFAULT
	msgbox Emerald_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_EMERALD_PONDS_RACE
	releaseall
	end

Emerald_Text_NovaCompetitiveOnly:
	.string "Emerald Grove full pond network.\n"
	.string "Small bridges, dense tree coverage, southern coastal paths.\n"
	.string "Race me the grove. No help. Beat me.$"
```
Locked to Emerald Grove ponds and bridges on the official pixel map.

### Route 6 — south of central river into Emerald Grove competitive Nova race
```
Route6_EventScript_GroveApproachRaceV167::
	lockall
	msgbox Route6_Text_GroveApproach, MSGBOX_DEFAULT
	msgbox Route6_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE6_GROVE_RACE
	releaseall
	end

Route6_Text_NovaCompetitiveOnly:
	.string "Route 6 south of the central river into Emerald Grove.\n"
	.string "Path curvatures through dense trees.\n"
	.string "Race me the route. No support.$"
```
Locked to Route 6 approaches on the official pixel map.

### Route 7 — southern coastal path with islets competitive Nova race
```
Route7_EventScript_CoastalIsletsRaceV167::
	lockall
	msgbox Route7_Text_CoastalIslets, MSGBOX_DEFAULT
	msgbox Route7_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE7_ISLETS_RACE
	releaseall
	end

Route7_Text_NovaCompetitiveOnly:
	.string "Route 7 southern coastal path with small islets.\n"
	.string "Toward Mistral crossing, pond edges.\n"
	.string "Race me the coast. No guidance.$"
```
Locked to Route 7 coastal path and islets on the official pixel map.

### Residual legendary chamber refinements (v16.7)
- Celebi: Crystalwood lake depths with refined boardwalk densities and pond links.
- Rayquaza: Frostpeak multi-peak summits with exact snow pixel gradients.
- Darkrai: Duskwood lake center with dusk-palette path orientations.
- Giratina: Black Eclipse castle throne room + inner vortex particle density layers.
Competitive Nova interruptions at exact refined landmarks including Emerald ponds: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v16.7)
- Grass Ace near Emerald Grove ponds (Venusaur, Sceptile, Meowscarada)
- Water Ace near Route 7 coastal islets (Blastoise, Swampert, Quaquaval)
- Bug Ace near Verdant Forest lake edges (Scizor, Volcarona, Lokix)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, grove ponds, coastal islets, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v16.7)
Intensity scaling and companion following extended to Emerald Grove full pond network, Route 6/7 coastal approaches, residual legendary full chambers with refined stair counts / snow gradients / vortex layers / lake centers, and remaining southern route edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including ponds, islets, dock angles, and vortex outer fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
