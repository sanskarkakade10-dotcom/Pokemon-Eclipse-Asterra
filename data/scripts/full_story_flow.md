# Full Story Flow — Pokémon Eclipse: Asterra (v17.1)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v17.0 retained through Elite Four interiors, gym rematches, remaining route edges, island full interiors, residual refinements.]

## Deeper residual legendary full chambers, Tidefall/Mistral expanded interiors, additional specialized Aces, Journey QoL deepening (v17.1)

### Residual legendary site full chambers — competitive Nova race stubs
```
Residual_EventScript_FullChambersRaceV171::
	lockall
	msgbox Residual_Text_FullChambers, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_CHAMBERS_RACE
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Residual chambers: Celestia temple inner tiers with exact stair counts.\n"
	.string "Frostpeak multi-peak summits with snow pixel gradients and distinct shapes.\n"
	.string "Duskwood lake center, Crystalwood lake depths, Desert Ruins lowest levels.\n"
	.string "Black Eclipse castle throne room + inner vortex particle layers.\n"
	.string "Race me the chambers. No help. Beat me.$"
```
Locked to exact pixel-map landmarks (temple multi-tier stairs, multi-peak snow gradients, lake centers/depths, ruins lowest floors, castle courtyard + vortex layers).

### Tidefall Island and Mistral Isle expanded settlement interiors
- Tidefall: southwest dock with precise plank angles, full building cluster counts, small bridges, settlement paths.
- Mistral: isolated southeast dock with precise plank angles, building clusters, settlement interiors.
Competitive Nova races at exact dock angles and building clusters: no support.

### Additional specialized Gen 1-9 NPC Aces (v17.1)
- Psychic Ace near Celestia Highlands temple stairs (Gardevoir, Hatterene, Indeedee)
- Rock Ace near Desert Ruins / Route 4 dunes (Tyranitar, Gigalith, Iron Thorns)
- Ice Ace near Frostpeak peaks / Snowcrest Cave (Baxcalibur, Chien-Pao, Weavile)
- Electric Ace near Stormpeak City clusters (Miraidon, Raichu, Kilowattrel)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, island interiors, remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v17.1)
Intensity scaling and companion following extended to residual legendary full chambers (exact stair counts, snow pixel gradients, vortex particle layers, lake centers/depths, ruins lowest floors), Tidefall/Mistral expanded settlement interiors with precise dock angles, and remaining route edges. Eclipse Arena rematch notes for residual sites and islands, with following companions enabled near all refined landmarks including temple tiers, peak summits, lake centers, and island docks.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
