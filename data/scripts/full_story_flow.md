# Full Story Flow — Pokémon Eclipse: Asterra (v34.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v33.0 retained through Tidefall/Mistral island full settlement interiors, Sunspire Desert full dune patterns and Desert Ruins multi-level, more specialized Gen 1-9 NPCs, etc.]

## Azure Marshes full boardwalk network, Emerald Grove full pond network, Crystalwood/Duskwood lake perimeters, more specialized Gen 1-9 NPCs, Journey QoL deepening (v34.0)

### Azure Marshes / Emerald Grove — competitive Nova race stubs
```
Marshes_EventScript_FullBoardwalkPondRaceV340::
	lockall
	msgbox Marshes_Text_FullBoardwalkNetwork, MSGBOX_DEFAULT
	msgbox Marshes_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_AZURE_MARSHES_RACE
	releaseall
	end

Marshes_Text_NovaCompetitiveOnly:
	.string "Azure Marshes full boardwalk network and wetland densities, Emerald Grove full southern pond network with small bridges and dense tree coverage.\n"
	.string "Race the marshes and ponds. No support.$"
```
Locked to exact pixel-map Azure Marshes boardwalks and Emerald Grove ponds.

### Crystalwood Forest / Duskwood — competitive Nova race stubs
```
Forests_EventScript_LakePerimeterRaceV340::
	lockall
	msgbox Forests_Text_FullLakePerimeters, MSGBOX_DEFAULT
	msgbox Forests_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_CRYSTALWOOD_RACE
	releaseall
	end

Forests_Text_NovaCompetitiveOnly:
	.string "Crystalwood Forest large central lake full perimeter and boardwalk densities, Duskwood smaller eastern lake full edge paths and forest densities.\n"
	.string "Race the lakes. No guidance.$"
```
Locked to exact pixel-map Crystalwood large lake and Duskwood lake edge.

### Additional specialized Gen 1-9 NPC Aces (v34.0)
- Water/Grass Ace on Azure Marshes boardwalks and Emerald Grove ponds (Swampert, Ludicolo, Lotad, Azumarill, Ferrothorn)
- Psychic/Fairy Ace on Crystalwood lake perimeter and Duskwood edge paths (Gardevoir, Hatterene, Indeedee, Alakazam, Togekiss)
- Ghost/Dark Ace on Duskwood lake edge and forest densities (Gengar, Mimikyu, Tyranitar, Honchkrow, Spiritomb)
- Bug/Flying Ace on Emerald Grove dense trees and Azure edges (Scizor, Yanmega, Vivillon, Ledian, Volcarona)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual marsh boardwalks, grove ponds, lake perimeters, and remaining forest edges: no guidance or support.

### Journey-inspired QoL deepening (v34.0)
Intensity scaling and companion following extended to Azure Marshes full boardwalk network, Emerald Grove full pond network with bridges, Crystalwood Forest large lake full perimeter, Duskwood lake edge paths, and all prior landmarks. Eclipse Arena rematch notes for marshes, groves, forest lakes, residual sites, and residual legendary interruptions, with following companions enabled near all refined landmarks including wetland and forest edges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
