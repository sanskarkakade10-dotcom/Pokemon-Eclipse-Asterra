# Full Story Flow — Pokémon Eclipse: Asterra (v13.6)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v13.5 retained through Route 12/17 refinements, island docks, residual chambers, specialized Aces, gym interiors, rematches, Eclipse Arena.]

## Route 3 / Route 19 Harbor docks, Azure Marshes, Sunspire Desert, Black Eclipse vortex (v13.6)

### Route 3 / Harbor City — multi-building docks and industrial competitive Nova race
```
Route3_EventScript_HarborDocksV13_6::
	lockall
	msgbox Route3_Text_DockPlanksToLighthouse, MSGBOX_DEFAULT
	msgbox Route3_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE3_HARBOR_RACE
	releaseall
	end

Route3_Text_NovaCompetitiveOnly:
	.string "Harbor docks. Wooden planks, industrial roofs.\n"
	.string "Lighthouse in the distance. I race you there.\n"
	.string "No shared items. Pure competition.$"
```
Locked to Harbor City multi-building docks, industrial layouts, and lighthouse visible on the official pixel map.

### Route 19 — coastal path from Twilight to Azure Marshes to Harbor
Competitive Nova race along full coastal path: dusk-palette buildings, boardwalks, lighthouse approaches. Nova: "Coastal path. Count the docks yourself. Beat me."

### Azure Marshes — full boardwalk network
Boardwalk densities, lake edges, path curvatures through marshes. Competitive Nova interruption: "Marshes boardwalks. Figure the path. Then race me."

### Sunspire Desert — full dune patterns and oasis approaches
Dune patterns, multi-level Desert Ruins surroundings, Mirage Town edge. Competitive Nova: "Desert dunes. No guidance. Race me to the ruins."

### Black Eclipse Zone — outer-to-inner vortex gradient and castle approach
Purple vortex particle density layers, outer field to inner castle courtyard and throne room approach. Competitive Nova race: "Vortex gradient. Exact layers. Beat me before the castle."

### Additional specialized Gen 1-9 NPC Aces
- Water Ace near Harbor docks (Gyarados, Swampert, Dondozo)
- Grass Ace in Azure Marshes (Venusaur, Rillaboom, Ogerpon)
- Ground Ace in Sunspire Desert (Garchomp, Great Tusk, Sandy Shocks)
- Ghost Ace near Duskwood edge (Gengar, Annihilape, Flutter Mane)
- Flying Ace near Seabreeze lighthouse (Salamence, Corviknight, Kilowattrel)

All teams mix Gen 1-9; levels scaled; independent of the player.

### Journey-inspired QoL deepening
Intensity scaling and companion following extended to Harbor docks, Azure boardwalks, desert dunes, and Black Eclipse vortex edges. Eclipse Arena rematch notes for remaining gyms and E4.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
