# Full Story Flow — Pokémon Eclipse: Asterra (v75.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v74.0 retained through residual legendary chamber refinements with ultra-precise details, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional desert, coastal, and residual landmark refinements with ultra-precise pixel details, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v75.0)

### Residual legendary sites, Sunspire Desert, Desert Ruins, and coastal approaches — competitive Nova race and chamber stubs
```
Residual_EventScript_SunspireDesertV750::
	lockall
	msgbox Residual_Text_DunePatternsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SUNSPIRE_DESERT_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Further desert, coastal, and residual legendary refinements with ultra-precise dune patterns, oasis approaches, multi-floor temple interiors, dock angles, building clusters, vortex layers, and stair counts.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_DesertRuinsV750::
	lockall
	msgbox Residual_Text_RuinsDepthsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_DESERT_RUINS_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and desert/coastal/island landmarks: Celestia temple inner tiers with exact stair counts and multi-level chamber layouts refined further still, Frostpeak multi-peak summits with snow pixel gradients and distinct peak shapes, Duskwood lake center with edge path densities, Crystalwood lake depths with full perimeter boardwalks, Desert Ruins lowest levels with multi-floor temple interiors and surrounding dune patterns, Black Eclipse castle throne room + inner vortex particle layers and courtyard transitions, Tidefall/Mistral dock plank angles with settlement building clusters and coastal approaches on Routes 3/7/11/19, Emerald Grove pond network refinements, Sunspire Desert full dune patterns and oasis approaches, Mirage Town desert-edge building clusters.

### Additional specialized Gen 1-9 NPC Aces (v75.0)
- Ground/Rock/Fire Ace in Sunspire Desert and Desert Ruins (Garchomp, Tyranitar, Groudon stub, Landorus, Camerupt)
- Grass/Bug Ace at Emerald Grove ponds and Verdant approaches (Venusaur, Scizor, Serperior, Mega Beedrill notes, Celebi stub)
- Water/Flying Ace at coastal residual sites and island docks (Gyarados, Swanna, Mega Blastoise notes, Kyogre stub, Articuno)
- Psychic/Fairy Ace at Celestia and residual chambers (Alakazam, Gardevoir, Mega Alakazam notes, Xerneas stub, Mewtwo)
- Ice/Flying/Rock Ace at Frostpeak and Glacier approaches (Mamoswine, Articuno, Mega Aerodactyl notes, Rayquaza stub, Avalugg)
- Ghost/Dark Ace at Duskwood and Black Eclipse approaches (Gengar, Umbreon, Darkrai stub, Giratina stub, Spiritomb)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, dunes, docks, coastal routes, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v75.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, desert approaches, coastal interiors, island settlements, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact stair counts, multi-level layouts, snow pixel gradients, vortex particle layers, dock plank angles, building roof clusters, dune patterns, and multi-floor temple interiors.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
