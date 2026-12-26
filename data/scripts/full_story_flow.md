# Full Story Flow — Pokémon Eclipse: Asterra (v32.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v31.0 retained through Crystalwood full lake perimeter, Duskwood full paths, Azure full boardwalk network, Desert Ruins multi-level, Glacier Pass/Snowcrest, islands interiors, more specialized Gen 1-9 NPCs, etc.]

## Frostpeak multi-peak full approaches and residual Rayquaza summits, Black Eclipse full vortex gradient + castle courtyard/throne refinements, more specialized Gen 1-9 NPCs, Journey QoL deepening (v32.0)

### Frostpeak Mountains — competitive Nova race stubs
```
Frostpeak_EventScript_MultiPeakApproachesRaceV320::
	lockall
	msgbox Frostpeak_Text_MultiPeakSnowGradients, MSGBOX_DEFAULT
	msgbox Frostpeak_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_FROSTPEAK_PEAKS_RACE
	releaseall
	end

Frostpeak_Text_NovaCompetitiveOnly:
	.string "Frostpeak Mountains multi-peak full approaches with distinct peak shapes, uneven snow density gradients, and residual Rayquaza sites at peak summits.\n"
	.string "Race the peaks. No support.$"
```
Locked to exact pixel-map Frostpeak multi-peak northern range, snow gradients, residual Rayquaza summits.

### Black Eclipse Zone — competitive Nova race stubs
```
BlackEclipse_EventScript_FullVortexCastleRaceV320::
	lockall
	msgbox BlackEclipse_Text_OuterToInnerVortexCastle, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_VORTEX_RACE
	releaseall
	end

BlackEclipse_Text_NovaCompetitiveOnly:
	.string "Black Eclipse Zone full outer-to-inner vortex gradient with particle density layers, multi-tower castle courtyard and throne room refinements.\n"
	.string "Race the vortex. No guidance.$"
```
Locked to exact pixel-map Black Eclipse purple vortex field, multi-tower castle, Route 16 approaches.

### Additional specialized Gen 1-9 NPC Aces (v32.0)
- Fire/Steel Ace on Frostpeak foothills and Stormpeak approaches (Heatran-inspired, Magnezone, Excadrill, Torkoal, Aggron)
- Psychic/Fairy Ace on Celestia temple multi-level and residual sites (Alakazam, Gardevoir, Togekiss, Espeon, Sylveon)
- Electric/Flying Ace on Stormpeak City clusters and Route 16 vortex edge (Zapdos-inspired, Manectric, Noivern, Ampharos, Corviknight)
- Dragon/Fairy Ace on Black Eclipse castle courtyard and residual Giratina site (Garchomp, Salamence, Goodra, Togekiss, Giratina-inspired)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual peak summits, vortex layers, castle throne room, temple stairs, lake depths, ruins lowest floors, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v32.0)
Intensity scaling and companion following extended to Frostpeak Mountains multi-peak full approaches with snow density gradients and residual Rayquaza summits, Black Eclipse Zone full outer-to-inner vortex gradient with particle density layers and castle multi-tower courtyard/throne room refinements, and all prior landmarks. Eclipse Arena rematch notes for multi-peak approaches, vortex gradients, castle courtyards, residual summits, and residual sites, with following companions enabled near all refined landmarks including northern peaks and vortex edges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
