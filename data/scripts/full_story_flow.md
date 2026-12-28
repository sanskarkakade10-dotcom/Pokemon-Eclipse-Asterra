# Full Story Flow — Pokémon Eclipse: Asterra (v42.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v41.0 retained through Black Eclipse Zone outer-to-inner vortex gradient, castle approach and courtyard, Umbra confrontation refinements, more specialized Gen 1-9 NPCs, residual interruptions, etc.]

## Frostpeak Mountains residual summits, Snowcrest Cave full chambers, Glacier Pass ice bridges, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v42.0)

### Frostpeak Mountains — competitive Nova race and residual stubs
```
Frostpeak_EventScript_SummitRaceV420::
	lockall
	msgbox Frostpeak_Text_MultiPeakSnowGradients, MSGBOX_DEFAULT
	msgbox Frostpeak_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_FROSTPEAK_SUMMIT_RACE
	releaseall
	end

Frostpeak_Text_NovaCompetitiveOnly:
	.string "Frostpeak Mountains multi-peak snow density variations, distinct peak shapes, residual Rayquaza summits, Snowcrest Cave full multi-chamber ice formations and depths, Glacier Pass ice bridges and snow gradients.\n"
	.string "Race the peaks. No support.$"
```
Locked to exact pixel-map Frostpeak multi-peak snow gradients, Snowcrest Cave entrance and full chambers, Glacier Pass connecting Iceveil to Stormpeak, Route 15 foothills, residual legendary sites on summits.

### Additional specialized Gen 1-9 NPC Aces (v42.0)
- Ice/Flying Ace on Frostpeak summits and residual Rayquaza sites (Articuno, Swanna, Talonflame, Corviknight, Rayquaza)
- Rock/Ice Ace on Snowcrest Cave chambers and Glacier Pass ice bridges (Tyranitar, Rhyperior, Glaceon, Weavile, Regice)
- Electric/Ice Ace on Stormpeak approaches and mountain paths (Electivire, Magnezone, Rotom-Frost, Zapdos, Zekrom)
- Dragon/Ice Ace on multi-peak approaches and residual interruptions (Dragonite, Salamence, Goodra, Baxcalibur, Kyurem)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual mountain summits, cave depths, ice bridges, and legendary sites: no guidance or support.

### Journey-inspired QoL deepening (v42.0)
Intensity scaling and companion following extended to Frostpeak Mountains full multi-peak approaches, Snowcrest Cave chambers, Glacier Pass ice bridges, residual Rayquaza sites, Route 15, and all prior landmarks. Eclipse Arena rematch notes for endgame mountain zones, residual sites, and residual legendary interruptions, with following companions enabled near all refined landmarks including snow gradients and ice formations.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
