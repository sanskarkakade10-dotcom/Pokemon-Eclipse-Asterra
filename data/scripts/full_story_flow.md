# Full Story Flow — Pokémon Eclipse: Asterra (v13.7)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v13.6 retained through Harbor docks, Azure Marshes, Sunspire Desert, Black Eclipse vortex, specialized Aces, gym interiors, rematches, Eclipse Arena.]

## Emerald Grove ponds, Route 4/5/6/7 edges, residual chambers (v13.7)

### Emerald Grove — full southern pond network
```
EmeraldGrove_EventScript_PondNetworkV13_7::
	lockall
	msgbox EmeraldGrove_Text_PondsAndBridges, MSGBOX_DEFAULT
	msgbox EmeraldGrove_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_EMERALD_GROVE_RACE
	releaseall
	end

EmeraldGrove_Text_NovaCompetitiveOnly:
	.string "Emerald Grove. Southern ponds, small bridges.\n"
	.string "Dense trees. Count the ponds yourself.\n"
	.string "Race me through them. No help.$"
```
Locked to Emerald Grove southern green grove ponds, small bridges, and dense tree coverage on the official pixel map.

### Route 4 / Route 5 / Route 6 / Route 7 — coastal and desert edge refinements
Competitive Nova races along Route 4 western desert approaches near Mirage Town and Desert Ruins, Route 5 southern coastal desert edge, Route 6 Emerald Grove approaches, and Route 7 southern coastal path with small islets. Nova: "Desert edge. Coastal islets. Figure the path. Then beat me."

### Residual legendary chamber expansions
- Celestia temple inner tiers with exact stair counts
- Frostpeak multi-peak summits with snow pixel gradients
- Duskwood lake center
- Crystalwood lake depths
- Desert Ruins lowest levels with dune patterns
- Black Eclipse castle throne room + inner vortex particle layers
Competitive Nova interruptions at each residual site: no guidance, pure race to the chamber.

### Additional specialized Gen 1-9 NPC Aces
- Bug Ace near Emerald Grove ponds (Scizor, Volcarona, Lokix)
- Fairy Ace near Celestia temple approaches (Togekiss, Flutter Mane, Iron Valiant)
- Poison Ace in Duskwood edge (Gengar, Toxapex, Glimmora)
- Normal Ace on Route 1 bridges (Snorlax, Ursaluna, Terapagos)
- Dragon Ace near Stormpeak clusters (Dragonite, Garchomp, Baxcalibur)

All teams mix Gen 1-9; levels scaled; independent of the player.

### Journey-inspired QoL deepening
Intensity scaling and companion following extended to Emerald Grove ponds, Route 4/5/6/7 edges, residual legendary chambers, and remaining island interiors. Eclipse Arena rematch notes for all gyms and E4.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
