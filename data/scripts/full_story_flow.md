# Full Story Flow — Pokémon Eclipse: Asterra (v36.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v35.0 retained through Verdant Forest full lake boardwalks, Seabreeze/Harbor coastal refinements, more specialized Gen 1-9 NPCs, etc.]

## Frostpeak Mountains multi-peak approaches, Snowcrest Cave full chambers, Glacier Pass ice bridges, more specialized Gen 1-9 NPCs, Journey QoL deepening (v36.0)

### Frostpeak Mountains / Route 15 / Snowcrest Cave — competitive Nova race stubs
```
Mountains_EventScript_MultiPeakRaceV360::
	lockall
	msgbox Mountains_Text_MultiPeakApproaches, MSGBOX_DEFAULT
	msgbox Mountains_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_FROSTPEAK_RACE
	releaseall
	end

Mountains_Text_NovaCompetitiveOnly:
	.string "Frostpeak Mountains multi-peak snow density variations and distinct peak shapes, Snowcrest Cave full multi-chamber ice formations and depths, Glacier Pass ice bridges and snow gradients, Route 15 full approaches to foothills.\n"
	.string "Race the peaks. No support.$"
```
Locked to exact pixel-map Frostpeak peaks, Snowcrest Cave entrance and depths, Glacier Pass.

### Additional specialized Gen 1-9 NPC Aces (v36.0)
- Ice/Flying Ace on Frostpeak multi-peak approaches and Glacier Pass (Articuno, Swanna, Delibird, Froslass, Cryogonal)
- Rock/Ice Ace on Snowcrest Cave full chambers and Route 15 foothills (Tyranitar, Avalugg, Steelix, Glaceon, Rhyperior)
- Electric/Ice Ace on Stormpeak approaches and residual summits (Electivire, Rotom-Frost, Magnezone, Jolteon, Beartic)
- Dragon/Ice Ace on high peak residual sites (Garchomp, Kyurem, Dragonite, Weavile, Abomasnow)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual mountain peaks, cave depths, ice bridges, and foothill approaches: no guidance or support.

### Journey-inspired QoL deepening (v36.0)
Intensity scaling and companion following extended to Frostpeak Mountains multi-peak approaches, Snowcrest Cave full chambers, Glacier Pass ice bridges, Route 15 foothills, and all prior landmarks. Eclipse Arena rematch notes for mountains, caves, residual sites, and residual legendary interruptions (especially Rayquaza), with following companions enabled near all refined landmarks including northern mountain edges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
