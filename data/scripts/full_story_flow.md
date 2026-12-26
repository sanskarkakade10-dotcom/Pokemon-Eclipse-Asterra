# Full Story Flow — Pokémon Eclipse: Asterra (v30.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v29.0 retained through Tidefall/Mistral island settlement interiors with precise dock angles, northern Frostpeak/Snowcrest approaches, desert dune patterns, more specialized Gen 1-9 NPCs, etc.]

## Route 19 full coastal path refinements, Emerald Grove full pond network, deeper residual chambers, more specialized Gen 1-9 NPCs, Journey QoL deepening (v30.0)

### Route 19 — competitive Nova race stubs
```
Route19_EventScript_FullCoastalPathRaceV300::
	lockall
	msgbox Route19_Text_FullCoastalLighthouseDockBoardwalk, MSGBOX_DEFAULT
	msgbox Route19_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE19_COASTAL_RACE
	releaseall
	end

Route19_Text_NovaCompetitiveOnly:
	.string "Route 19 full coastal path from Twilight Town dusk-palette buildings and lighthouse through Azure Marshes boardwalks to Harbor City multi-building docks.\n"
	.string "Race the coast. No help.$"
```
Locked to exact pixel-map Route 19 coastal path, Twilight lighthouse, Azure boardwalks, Harbor docks and industrial layouts.

### Emerald Grove — competitive Nova race stubs
```
EmeraldGrove_EventScript_FullPondNetworkRaceV300::
	lockall
	msgbox EmeraldGrove_Text_FullPondNetworkBridges, MSGBOX_DEFAULT
	msgbox EmeraldGrove_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_EMERALD_GROVE_POND_RACE
	releaseall
	end

EmeraldGrove_Text_NovaCompetitiveOnly:
	.string "Emerald Grove full pond network with southern green grove ponds, small bridges, path curvatures, and dense tree coverage.\n"
	.string "Race the grove. No help.$"
```
Locked to exact pixel-map Emerald Grove southern ponds, small bridges, dense trees, Route 6/7 approaches.

### Deeper residual legendary site chambers — competitive Nova interruptions
```
Residual_EventScript_DeeperChambersV300::
	lockall
	msgbox Residual_Text_DeeperChambers, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_DEEPER_CHAMBERS
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Deeper residual legendary site chambers: Celestia temple inner tiers with exact stair counts, Frostpeak multi-peak summits with snow pixel gradients, Duskwood lake center, Crystalwood lake depths, Desert Ruins lowest levels, Black Eclipse castle throne room + inner vortex particle layers.\n"
	.string "Interruptions only. No support.$"
```

### Additional specialized Gen 1-9 NPC Aces (v30.0)
- Grass/Water Ace on Emerald Grove full pond network and Azure Marshes boardwalks (Sceptile, Swampert, Torterra, Primarina, Lotad line)
- Flying/Electric Ace on Route 19 coastal path and Harbor docks (Pidgeot, Zapdos-inspired, Manectric, Kilowattrel, Emolga)
- Psychic/Fairy Ace on Celestia Highlands residual temple tiers (Gardevoir, Togekiss, Alakazam, Sylveon, Espurr)
- Dark/Ghost Ace on Duskwood lake center and Black Eclipse residual chambers (Umbreon, Gengar, Darkrai-inspired, Spiritomb, Mimikyu)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, coastal paths, pond networks, boardwalks, vortex layers, temple stairs, highland paths, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v30.0)
Intensity scaling and companion following extended to Route 19 full coastal path with lighthouse/dock/boardwalk details, Emerald Grove full pond network with small bridges and dense tree coverage, deeper residual legendary site chambers (exact stair counts, snow pixel gradients, lake centers/depths, ruins lowest floors, castle throne room + inner vortex), and all prior landmarks. Eclipse Arena rematch notes for coastal paths, pond networks, residual chambers, vortex layers, temple stairs, highland paths, and residual sites, with following companions enabled near all refined landmarks including coastal edges, pond perimeters, and route edges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
