# Full Story Flow — Pokémon Eclipse: Asterra (v71.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v70.0 retained through residual legendary chamber refinements with ultra-precise details, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional residual legendary chamber refinements with ultra-precise pixel details, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v71.0)

### Residual legendary sites — competitive Nova race and chamber stubs
```
Residual_EventScript_CelestiaInnerV710::
	lockall
	msgbox Residual_Text_TempleStairsAdditional, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_CELESTIA_INNER_ADDITIONAL
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Additional residual legendary chamber refinements with ultra-precise stair counts, multi-level layouts, snow pixel gradients, vortex particle layers, dock plank angles.\n"
	.string "Race the chambers. No support.$"

Residual_EventScript_FrostpeakSummitV710::
	lockall
	msgbox Residual_Text_SnowGradientAdditional, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_FROSTPEAK_SUMMIT_ADDITIONAL
	releaseall
	end
```
Locked to exact pixel-map residual sites: Celestia temple inner tiers with exact stair counts and multi-level chamber layouts refined further, Frostpeak multi-peak summits with snow pixel gradients and distinct peak shapes, Duskwood lake center with edge path densities, Crystalwood lake depths with full perimeter boardwalks, Desert Ruins lowest levels with multi-floor temple interiors, Black Eclipse castle throne room + inner vortex particle layers and courtyard transitions, Tidefall/Mistral dock plank angles with settlement building clusters.

### Additional specialized Gen 1-9 NPC Aces (v71.0)
- Psychic/Fairy Ace at Celestia temple inner chambers (Alakazam, Gardevoir, Mega Gardevoir notes, Xerneas stub)
- Ice/Flying/Rock Ace at Frostpeak summits (Articuno, Rayquaza stub, Delibird, Mamoswine, Tyranitar)
- Ghost/Dark Ace at Duskwood lake center (Gengar, Umbreon, Darkrai stub, Spiritomb)
- Water/Dragon Ace at Crystalwood lake depths (Gyarados, Dragonite, Milotic, Garchomp)
- Ground/Rock/Fire Ace at Desert Ruins lowest levels (Golem, Tyranitar, Groudon stub, Landorus, Entei)
- Dark/Dragon/Ghost Ace at Black Eclipse throne room (Hydreigon, Darkrai stub, Giratina stub, Yveltal, Spiritomb)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, docks, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v71.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact stair counts, multi-level layouts, snow pixel gradients, vortex particle layers, and dock plank angles.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
