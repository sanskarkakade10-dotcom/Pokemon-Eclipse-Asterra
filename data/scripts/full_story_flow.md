# Full Story Flow — Pokémon Eclipse: Asterra (v16.9)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v16.8 retained through Tidefall/Mistral island settlement interiors with precise dock angles, Route 5 coastal desert edges, Flying/Ground/Fairy Aces, residual refinements.]

## Black Eclipse Zone full vortex gradient and castle courtyard approach, Route 16 full path, more Aces, residual refinements (v16.9)

### Black Eclipse Zone — outer-to-inner vortex gradient and castle courtyard competitive Nova race
```
BlackEclipse_EventScript_VortexCastleRaceV169::
	lockall
	msgbox BlackEclipse_Text_VortexCastle, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_VORTEX_RACE
	releaseall
	end

BlackEclipse_Text_NovaCompetitiveOnly:
	.string "Black Eclipse Zone outer-to-inner vortex gradient and castle courtyard.\n"
	.string "Particle density layers, multi-tower heights, throne room approach.\n"
	.string "Race me the vortex. No help. Beat me.$"
```
Locked to Black Eclipse purple vortex field and multi-tower castle on the official pixel map.

### Route 16 — full Black Eclipse approach forests and vortex edge competitive Nova race
```
Route16_EventScript_ApproachRaceV169::
	lockall
	msgbox Route16_Text_Approach, MSGBOX_DEFAULT
	msgbox Route16_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE16_APPROACH_RACE
	releaseall
	end

Route16_Text_NovaCompetitiveOnly:
	.string "Route 16 full approach through forests to Black Eclipse vortex edge.\n"
	.string "Tree density clusters, path curvatures, purple field transition.\n"
	.string "Race me the approach. No support.$"
```
Locked to Route 16 forests and vortex edge on the official pixel map.

### Residual legendary chamber refinements (v16.9)
- Celebi: Crystalwood lake depths with refined boardwalk densities and island links.
- Rayquaza: Frostpeak multi-peak summits with exact snow pixel gradients.
- Darkrai: Duskwood lake center with dusk-palette path orientations.
- Giratina: Black Eclipse castle throne room + inner vortex particle density layers, refined with courtyard transitions.
Competitive Nova interruptions at exact refined landmarks including vortex gradient: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v16.9)
- Ghost Ace near Duskwood lake edge / Route 16 approach (Gengar, Mimikyu, Flutter Mane)
- Dragon Ace near Black Eclipse vortex edge / Stormpeak approaches (Dragonite, Garchomp, Baxcalibur)
- Electric Ace near Stormpeak City clusters / Route 16 (Zapdos, Raikou, Miraidon)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, vortex edges, Route 16 approaches, and remaining coastal/mountain routes: no guidance or support.

### Journey-inspired QoL deepening (v16.9)
Intensity scaling and companion following extended to Black Eclipse full vortex gradient and castle courtyard, Route 16 full approach forests, residual legendary full chambers with refined stair counts / snow gradients / vortex layers / lake centers, and remaining edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including vortex outer fields, forest densities, and castle approaches.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
