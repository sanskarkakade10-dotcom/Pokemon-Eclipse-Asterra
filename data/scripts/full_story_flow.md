# Full Story Flow — Pokémon Eclipse: Asterra (v39.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v38.0 retained through Tidefall Island and Mistral Isle full settlement interiors with precise dock plank angles and building clusters, more specialized Gen 1-9 NPCs, residual legendary interruptions, etc.]

## Frostpeak Mountains multi-peak snow density variations and distinct peak shapes, Snowcrest Cave full multi-chamber ice formations and depths, Glacier Pass ice bridges and snow gradients, more specialized Gen 1-9 NPCs, residual Rayquaza interruptions, Journey QoL deepening (v39.0)

### Frostpeak Mountains / Snowcrest Cave / Glacier Pass — competitive Nova race stubs
```
Frostpeak_EventScript_MountainPeaksRaceV390::
	lockall
	msgbox Frostpeak_Text_MultiPeakApproaches, MSGBOX_DEFAULT
	msgbox Frostpeak_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_FROSTPEAK_RACE
	releaseall
	end

Frostpeak_Text_NovaCompetitiveOnly:
	.string "Frostpeak Mountains multi-peak snow density variations and distinct peak shapes, Snowcrest Cave full multi-chamber ice formations and depths, Glacier Pass ice bridges and snow gradients.\n"
	.string "Race the peaks. No support.$"
```
Locked to exact pixel-map Frostpeak multi-peak snow gradients, Snowcrest Cave entrance and depths, Glacier Pass ice bridges connecting Iceveil to Stormpeak.

### Additional specialized Gen 1-9 NPC Aces (v39.0)
- Ice/Flying Ace on Frostpeak multi-peak approaches and summits (Articuno, Froslass, Glaceon, Weavile, Abomasnow)
- Rock/Ice Ace on Snowcrest Cave full chambers and ice formations (Tyranitar, Rhyperior, Glalie, Mamoswine, Avalugg)
- Electric/Ice Ace on Glacier Pass ice bridges and snow gradients (Zapdos, Rotom, Electivire, Magnezone, Thundurus)
- Dragon/Ice Ace on residual Rayquaza summit sites and mountain peaks (Dragonite, Salamence, Garchomp, Hydreigon, Kyurem)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual mountain summits, cave depths, ice bridges, and foothill approaches: no guidance or support.

### Journey-inspired QoL deepening (v39.0)
Intensity scaling and companion following extended to Frostpeak Mountains multi-peak approaches, Snowcrest Cave full chambers, Glacier Pass ice bridges, Route 15 foothills, and all prior landmarks. Eclipse Arena rematch notes for northern mountains, residual sites, and residual legendary interruptions (especially Rayquaza), with following companions enabled near all refined landmarks including multi-peak snow gradients and ice bridges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
