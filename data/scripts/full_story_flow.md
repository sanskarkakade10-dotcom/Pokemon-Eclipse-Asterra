# Full Story Flow — Pokémon Eclipse: Asterra (v53.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v52.0 retained through Tidefall/Mistral island settlement interiors with precise dock angles and building clusters, remaining coastal route edges, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Frostpeak Mountains multi-peak snow density variations, Snowcrest Cave full multi-chamber ice formations, Glacier Pass ice bridges, more specialized Ice/Rock/Flying Gen 1-9 NPCs, residual Rayquaza interruptions, Journey QoL deepening (v53.0)

### Frostpeak Mountains — competitive Nova race and residual stubs
```
Frostpeak_EventScript_MultiPeakRaceV530::
	lockall
	msgbox Frostpeak_Text_MultiPeakApproach, MSGBOX_DEFAULT
	msgbox Frostpeak_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_FROSTPEAK_RACE
	releaseall
	end

Frostpeak_Text_NovaCompetitiveOnly:
	.string "Frostpeak Mountains multi-peak snow density variations and distinct peak shapes, residual Rayquaza interruptions at peak summits.\n"
	.string "Race the peaks. No support.$"
```
Locked to exact pixel-map Frostpeak multi-peak snow gradients, residual legendary interruptions at summits.

### Snowcrest Cave — competitive Nova race and residual stubs
```
Snowcrest_EventScript_FullChambersRaceV530::
	lockall
	msgbox Snowcrest_Text_ChambersApproach, MSGBOX_DEFAULT
	msgbox Snowcrest_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SNOWCREST_RACE
	releaseall
	end

Snowcrest_Text_NovaCompetitiveOnly:
	.string "Snowcrest Cave full multi-chamber ice formations and depths, residual interruptions at chamber entrances and ice bridges.\n"
	.string "Race the cave. No support.$"
```
Locked to exact pixel-map Snowcrest Cave entrance and multi-chamber interiors, residual legendary interruptions.

### Glacier Pass — competitive Nova race stubs
```
Glacier_EventScript_IceBridgesRaceV530::
	lockall
	msgbox Glacier_Text_PassApproach, MSGBOX_DEFAULT
	msgbox Glacier_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_GLACIER_RACE
	releaseall
	end

Glacier_Text_NovaCompetitiveOnly:
	.string "Glacier Pass ice bridges and snow gradients connecting Iceveil to Stormpeak, residual interruptions on the pass.\n"
	.string "Race the pass. No support.$"
```
Locked to exact pixel-map Glacier Pass ice bridges and snow density, residual legendary interruptions.

### Additional specialized Gen 1-9 NPC Aces (v53.0)
- Ice/Flying Ace on Frostpeak multi-peak approaches (Articuno, Swanna, Delibird, Mamoswine, Rayquaza)
- Rock/Ice Ace in Snowcrest Cave chambers (Regice, Tyranitar, Avalugg, Glaceon, Regirock)
- Flying/Electric Ace on Glacier Pass ice bridges (Zapdos, Rotom, Electivire, Corviknight, Thundurus)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at peak summits, cave chambers, and ice bridges: no guidance or support.

### Journey-inspired QoL deepening (v53.0)
Intensity scaling and companion following extended to Frostpeak Mountains multi-peak snow density variations, Snowcrest Cave full multi-chamber ice formations, Glacier Pass ice bridges, and all prior residual sites. Eclipse Arena rematch notes for mountain peaks, cave depths, and ice passes, with following companions enabled near all refined landmarks including multi-peak approaches, ice chambers, and glacier bridges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
