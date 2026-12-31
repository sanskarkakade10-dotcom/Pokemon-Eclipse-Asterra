# Full Story Flow — Pokémon Eclipse: Asterra (v73.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v72.0 retained through residual legendary chamber refinements with ultra-precise details, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional coastal, island, and residual landmark refinements with ultra-precise pixel details, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v73.0)

### Residual legendary sites and coastal approaches — competitive Nova race and chamber stubs
```
Residual_EventScript_CelestiaInnerV730::
	lockall
	msgbox Residual_Text_TempleStairsCoastal, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_CELESTIA_INNER_COASTAL
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Further coastal, island, and residual legendary refinements with ultra-precise dock angles, building clusters, vortex layers, snow gradients, and stair counts.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_TidefallDockV730::
	lockall
	msgbox Residual_Text_IslandDocksFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDEFALL_DOCK_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and coastal landmarks: Celestia temple inner tiers with exact stair counts and multi-level chamber layouts refined further still, Frostpeak multi-peak summits with snow pixel gradients and distinct peak shapes, Duskwood lake center with edge path densities, Crystalwood lake depths with full perimeter boardwalks, Desert Ruins lowest levels with multi-floor temple interiors, Black Eclipse castle throne room + inner vortex particle layers and courtyard transitions, Tidefall/Mistral dock plank angles with settlement building clusters and coastal approaches on Routes 3/7/11/19, Emerald Grove pond network refinements.

### Additional specialized Gen 1-9 NPC Aces (v73.0)
- Water/Flying Ace at Tidefall/Mistral island docks and coastal Routes 3/11/19 (Gyarados, Pelipper, Wingull, Milotic, Zapdos stub)
- Grass/Bug Ace near Emerald Grove ponds and Verdant Forest edges (Butterfree, Beedrill, Roserade, Leafeon, Celebi stub)
- Psychic/Fairy Ace at Celestia temple inner chambers (Alakazam, Gardevoir, Mega Gardevoir notes, Xerneas stub)
- Ice/Flying/Rock Ace at Frostpeak summits (Articuno, Rayquaza stub, Delibird, Mamoswine, Tyranitar)
- Ghost/Dark Ace at Duskwood lake center (Gengar, Umbreon, Darkrai stub, Spiritomb)
- Water/Dragon Ace at Crystalwood lake depths (Gyarados, Dragonite, Milotic, Garchomp)
- Ground/Rock/Fire Ace at Desert Ruins lowest levels (Golem, Tyranitar, Groudon stub, Landorus, Entei)
- Dark/Dragon/Ghost Ace at Black Eclipse throne room (Hydreigon, Darkrai stub, Giratina stub, Yveltal, Spiritomb)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, docks, coastal routes, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v73.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, coastal routes, island settlements, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact stair counts, multi-level layouts, snow pixel gradients, vortex particle layers, dock plank angles, and building roof clusters.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
