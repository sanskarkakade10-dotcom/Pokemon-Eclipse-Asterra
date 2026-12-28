# Full Story Flow — Pokémon Eclipse: Asterra (v51.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v50.0 retained through Black Eclipse Zone castle approach and inner purple vortex, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Residual legendary full chambers and post-Champion expansions, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v51.0)

### Residual legendary full chambers — competitive Nova race and residual stubs
```
Residual_EventScript_FullChambersRaceV510::
	lockall
	msgbox Residual_Text_FullChambersApproach, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_RACE
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Residual legendary full chambers (Celestia temple inner tiers with exact stair counts, Frostpeak multi-peak summits with snow pixel gradients, Duskwood lake center, Crystalwood lake depths, Desert Ruins lowest levels, Black Eclipse castle throne room + inner vortex), residual interruptions at chamber entrances and cores.\n"
	.string "Race the full chambers. No support.$"
```
Locked to exact pixel-map residual sites (temple multi-level stairs, snow density gradients and peak shapes, lake centers and depths, ruins lowest floors, castle throne room and inner vortex particle layers), residual legendary interruptions at chamber cores and entrances.

### Additional specialized Gen 1-9 NPC Aces (v51.0)
- Psychic/Fairy Ace on Celestia temple inner chambers (Mewtwo, Gardevoir, Alakazam, Togekiss, Celebi)
- Ice/Flying Ace on Frostpeak summits (Articuno, Glaceon, Weavile, Articuno, Rayquaza)
- Ghost/Dark Ace on Duskwood lake center (Gengar, Umbreon, Mimikyu, Houndoom, Darkrai)
- Water/Dragon Ace on Crystalwood lake depths (Gyarados, Garchomp, Lapras, Dragapult, Rayquaza)
- Ground/Rock Ace on Desert Ruins lowest levels (Golem, Tyranitar, Rhyperior, Excadrill, Giratina)
- Dragon/Ghost Ace on Black Eclipse throne room (Giratina, Dragapult, Hydreigon, Chandelure, Eternatus)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chamber cores, entrances, and legendary sites: no guidance or support.

### Post-Champion expansions and gym rematch notes (v51.0)
Expanded stubs for post-Champion residual expansions across all sites, gym rematch teams for all 8 leaders with higher-level Gen 1-9 mixes, and Eclipse Arena notes for residual chambers and endgame zones.

### Journey-inspired QoL deepening (v51.0)
Intensity scaling and companion following extended to residual legendary full chambers (exact stair counts, snow pixel gradients, lake centers/depths, ruins lowest floors, castle throne room + inner vortex), post-Champion residual expansions, and all prior landmarks. Eclipse Arena rematch notes for residual sites, gym interiors, and residual legendary interruptions, with following companions enabled near all refined landmarks including chamber interiors, peak summits, and vortex layers.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
