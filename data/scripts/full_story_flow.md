# Full Story Flow — Pokémon Eclipse: Asterra (v45.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v44.0 retained through Sunspire Desert full dune patterns, Mirage Town building clusters, Desert Ruins multi-level interiors and residual lowest levels, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, etc.]

## Emerald Grove full pond network, Route 6/7 coastal approaches, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v45.0)

### Emerald Grove / Route 6 / Route 7 — competitive Nova race and residual stubs
```
EmeraldGrove_EventScript_PondNetworkRaceV450::
	lockall
	msgbox EmeraldGrove_Text_PondNetworkCoastalApproaches, MSGBOX_DEFAULT
	msgbox EmeraldGrove_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_EMERALD_GROVE_RACE
	releaseall
	end

EmeraldGrove_Text_NovaCompetitiveOnly:
	.string "Emerald Grove full pond network with small bridges and dense tree coverage, Route 6 southern coastal approaches, Route 7 islet and lighthouse path, residual legendary site ties at grove lake centers.\n"
	.string "Race the ponds. No support.$"
```
Locked to exact pixel-map Emerald Grove pond clusters, small wooden bridges, dense green tree coverage, Route 6/7 coastal paths, small islets, lighthouse approaches, residual legendary interruptions at Emerald Grove lake center.

### Additional specialized Gen 1-9 NPC Aces (v45.0)
- Grass/Bug Ace on Emerald Grove full pond network and dense tree paths (Scizor, Heracross, Volcarona, Kartana, Genesect)
- Water/Grass Ace on Route 6/7 coastal approaches and pond edges (Ludicolo, Kingdra, Politoed, Tapu Fini, Kyogre)
- Fairy/Grass Ace on Emerald Grove lake center residual sites and small bridges (Whimsicott, Aromatisse, Tapu Bulu, Xerneas, Calyrex)
- Bug/Flying Ace on Route 7 islet paths and coastal lighthouse approaches (Yanmega, Vikavolt, Volcarona, Butterfree, Yveltal)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual Emerald Grove pond centers, Route 6/7 coastal paths, islet approaches, and legendary lake-center sites: no guidance or support.

### Journey-inspired QoL deepening (v45.0)
Intensity scaling and companion following extended to Emerald Grove full pond network, Route 6/7 coastal approaches, small islets and lighthouse paths, residual legendary lake centers, and all prior landmarks. Eclipse Arena rematch notes for endgame grove zones, residual sites, and residual legendary interruptions, with following companions enabled near all refined landmarks including pond bridge densities and coastal path curvatures.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
