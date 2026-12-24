# Full Story Flow — Pokémon Eclipse: Asterra (v17.4)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v17.3 retained through Desert Ruins multi-level, Sunspire dunes, coastal islets, residual chambers, island interiors, Journey QoL deepening.]

## Frostpeak multi-peak, Snowcrest Cave full chambers, Glacier Pass ice bridges, more Ice/Rock/Flying Aces (v17.4)

### Frostpeak Mountains multi-peak approaches and Snowcrest Cave — competitive Nova race stubs
```
Frostpeak_EventScript_MultiPeakRaceV174::
	lockall
	msgbox Frostpeak_Text_MultiPeak, MSGBOX_DEFAULT
	msgbox Frostpeak_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_FROSTPEAK_MULTI_PEAK_RACE
	releaseall
	end

Frostpeak_Text_NovaCompetitiveOnly:
	.string "Frostpeak multi-peak snow density variations, distinct peak shapes.\n"
	.string "Snowcrest Cave full multi-chamber ice formations and depths.\n"
	.string "Glacier Pass ice bridges and snow gradients. Race the peaks. No help.$"
```
Locked to exact pixel-map Frostpeak Mountains multi-peak snow density and distinct peak shapes, Snowcrest Cave full chambers (entrance + depths), Glacier Pass ice bridges, Iceveil Town snow-adjacent homes, Stormpeak City mountain building clusters, and Route 15 approaches to Snowcrest Cave / Frostpeak foothills.

### Additional specialized Gen 1-9 NPC Aces (v17.4)
- Ice Ace near Frostpeak peaks / Snowcrest Cave (Lapras, Baxcalibur, Glaceon, Weavile)
- Rock Ace near Glacier Pass / northern Route 15 (Tyranitar, Lycanroc, Golem)
- Flying Ace near Stormpeak high approaches / Iceveil cliffs (Corviknight, Staraptor, Noivern)
- Additional Ice/Flying mix near Route 13 northern edge and Route 15 foothills

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers (especially Rayquaza summit ties), northern mountain edges, cave interiors, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v17.4)
Intensity scaling and companion following extended to Frostpeak multi-peak summits, Snowcrest Cave full chambers, Glacier Pass ice bridges, Iceveil/Stormpeak clusters, residual legendary full chambers (Frostpeak summits, Snowcrest depths), Tidefall/Mistral expanded interiors, Desert Ruins multi-level, Sunspire dunes, coastal islets, and all route edges. Eclipse Arena rematch notes for northern mountain and cave sites, with following companions enabled near all refined landmarks including temple tiers, peak summits, lake centers, island docks, coastal islets, desert dunes, and ice bridges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
