# Full Story Flow — Pokémon Eclipse: Asterra (v66.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v65.0 retained through Black Eclipse Zone full outer-to-inner vortex gradient, multi-tower castle courtyard and throne room, Route 16 refinements, more specialized Dark/Ghost/Dragon/Psychic Gen 1-9 NPCs, residual interruptions (esp. Giratina), Journey QoL deepening, etc.]

## Frostpeak Mountains multi-peak snow gradients, Snowcrest Cave full chambers, Glacier Pass ice bridges, Iceveil/Stormpeak clusters, more specialized Ice/Rock/Flying Gen 1-9 NPCs, residual interruptions (esp. Rayquaza), Journey QoL deepening (v66.0)

### Frostpeak Mountains — competitive Nova race and peak/cave stubs
```
Frostpeak_EventScript_MultiPeakRaceV660::
	lockall
	msgbox Frostpeak_Text_SnowGradients, MSGBOX_DEFAULT
	msgbox Frostpeak_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_FROSTPEAK_RACE
	releaseall
	end

Frostpeak_Text_NovaCompetitiveOnly:
	.string "Frostpeak Mountains multi-peak snow gradients, Snowcrest Cave full chambers, Glacier Pass ice bridges, Iceveil/Stormpeak clusters.\n"
	.string "Race the peaks. No support.$"

Snowcrest_EventScript_FullChambersRaceV660::
	lockall
	msgbox Snowcrest_Text_IceFormations, MSGBOX_DEFAULT
	msgbox Frostpeak_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SNOWCREST_RACE
	releaseall
	end

GlacierPass_EventScript_IceBridgesRaceV660::
	lockall
	msgbox Glacier_Text_SnowGradients, MSGBOX_DEFAULT
	msgbox Frostpeak_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_GLACIER_RACE
	releaseall
	end
```
Locked to exact pixel-map Frostpeak Mountains with multi-peak snow density variations and distinct peak shapes, Snowcrest Cave multi-chamber ice formations, Glacier Pass ice bridges, Iceveil Town snow-adjacent homes, and Stormpeak City building clusters.

### Additional specialized Gen 1-9 NPC Aces (v66.0)
- Ice/Rock Ace on Frostpeak multi-peak approaches (Swinub, Piloswine, Mamoswine, Avalugg, Baxcalibur)
- Rock/Flying Ace near Snowcrest Cave entrance (Geodude, Graveler, Golem, Aerodactyl, Aerodactyl-Mega)
- Flying/Ice Ace in Glacier Pass ice bridges (Pidgey, Pidgeotto, Pidgeot, Articuno, Articuno-Galar)
- Ice/Dragon Ace near Iceveil/Stormpeak clusters (Snorunt, Glalie, Froslass, Dragonite, Baxcalibur)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at peak summits, cave chambers, ice bridges, and mountain approaches: no guidance or support.

### Journey-inspired QoL deepening (v66.0)
Intensity scaling and companion following extended to Frostpeak Mountains multi-peak snow gradients, Snowcrest Cave full chambers, Glacier Pass ice bridges, Iceveil/Stormpeak clusters, and all prior residual sites. Eclipse Arena rematch notes for the peaks, caves, and ice bridges, with following companions enabled near all refined landmarks including precise snow pixel gradients, ice formations, and peak shapes.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
