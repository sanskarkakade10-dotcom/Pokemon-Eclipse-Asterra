# Full Story Flow — Pokémon Eclipse: Asterra (v95.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v94.0 retained through Azure Marshes full boardwalk network, Route 19 coastal path refinements, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional Crystalwood Forest full lake perimeter and northern approaches, Route 10/13 refinements, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v95.0)

### Residual / mid-game landmark competitive Nova races and chamber stubs
```
Residual_EventScript_CrystalwoodNorthernV950::
	lockall
	msgbox Residual_Text_CrystalwoodNorthernDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_CRYSTALWOOD_NORTHERN_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Crystalwood Forest full lake perimeter (dense tree coverage, path curvatures, northern boardwalk densities, highland connections); Route 10/13 northern approaches to Crystalwood and Glacier Pass edge; residual interruptions at all prior sites.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV950::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and forest/highland landmarks: Crystalwood Forest full lake perimeter (dense tree coverage around large central lake, path curvatures, northern boardwalk densities, highland connections toward Celestia and Route 10/13); Route 10/13 northern approaches (Crystalwood northern edge to Glacier Pass foothills with path curvatures); residual chambers at all prior sites including Azure Marshes, Route 19 coastal, Tidefall/Mistral islands, Sunspire Desert, Desert Ruins, Emerald Grove, Aurora, Iceveil, Stormpeak, Duskwood, Route 12, Celestia temple, Harbor, islands, Snowcrest, Frostpeak, Black Eclipse vortex/castle, Glacier Pass.

### Additional specialized Gen 1-9 NPC Aces (v95.0)
- Psychic/Grass Ace at Crystalwood Forest lake perimeter and residual highland edges (Espeon, Leafeon, Mega Gardevoir notes, Alakazam)
- Water/Ice Ace at Route 10/13 northern approaches and residual Glacier Pass edges (Lapras, Dewgong, Mega Abomasnow notes, Walrein)
- Flying/Grass Ace at Crystalwood northern boardwalks and forest highland paths (Noctowl, Tropius, Mega Altaria notes, Pidgeot)
- Bug/Grass Ace at residual forest perimeters and tree density clusters (Scizor, Heracross, Mega Beedrill notes, Accelgor)
- Fairy/Psychic Ace at residual Celestia highland connections (Gardevoir, Espeon, Mega Gardevoir notes, Togekiss)
- Rock/Ice Ace at residual Glacier Pass approaches (Tyranitar, Abomasnow, Mega Tyranitar notes, Rhyperior)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, forest perimeters, highland approaches, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v95.0)
Intensity scaling and companion following extended to Crystalwood Forest full lake perimeter, Route 10/13 northern approaches, and all prior residual legendary full chambers with additional ultra-precise details. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact lake perimeter path curvatures, northern boardwalk densities, highland connection densities, tree density clusters, dock plank styles, lighthouse placements, wetland path curvatures, building cluster densities, dune patterns, pond bridge styles, roof color counts, snow density gradients, vortex particle density, and temple exterior matching Gym 3.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
