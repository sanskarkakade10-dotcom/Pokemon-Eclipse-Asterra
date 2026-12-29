# Full Story Flow — Pokémon Eclipse: Asterra (v57.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v56.0 retained through Azure Marshes full boardwalk network refinements and Emerald Grove pond network details, more specialized Grass/Water/Bug Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Frostpeak Mountains multi-peak snow density variations and distinct peak shapes, Snowcrest Cave full multi-chamber ice formations, Glacier Pass ice bridges and snow gradients, Stormpeak City building clusters, more specialized Ice/Electric/Flying Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v57.0)

### Frostpeak Mountains — competitive Nova race and multi-peak stubs
```
FrostpeakMountains_EventScript_MultiPeakRaceV570::
	lockall
	msgbox FrostpeakMountains_Text_PeakApproach, MSGBOX_DEFAULT
	msgbox FrostpeakMountains_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_FROSTPEAK_RACE
	releaseall
	end

FrostpeakMountains_Text_NovaCompetitiveOnly:
	.string "Frostpeak Mountains multi-peak snow density variations, distinct peak shapes, residual Rayquaza interruptions at summits.\n"
	.string "Race the peaks. No support.$"
```
Locked to exact pixel-map Frostpeak Mountains spanning the north with multiple white peaks, uneven snow cover, approaches from Route 15 and Glacier Pass.

### Snowcrest Cave — competitive Nova race and multi-chamber stubs
```
SnowcrestCave_EventScript_MultiChamberRaceV570::
	lockall
	msgbox SnowcrestCave_Text_ChamberApproach, MSGBOX_DEFAULT
	msgbox SnowcrestCave_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SNOWCREST_RACE
	releaseall
	end

SnowcrestCave_Text_NovaCompetitiveOnly:
	.string "Snowcrest Cave full multi-chamber ice formations and depths, residual interruptions in ice chambers.\n"
	.string "Race the caves. No support.$"
```
Locked to exact pixel-map Snowcrest Cave entrance in Frostpeak foothills, multi-chamber interior with ice formations.

### Glacier Pass — competitive Nova race and ice bridge stubs
```
GlacierPass_EventScript_IceBridgeRaceV570::
	lockall
	msgbox GlacierPass_Text_BridgeApproach, MSGBOX_DEFAULT
	msgbox GlacierPass_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_GLACIER_PASS_RACE
	releaseall
	end

GlacierPass_Text_NovaCompetitiveOnly:
	.string "Glacier Pass ice bridges and snow gradients between Iceveil Town and Stormpeak City, residual interruptions on bridges.\n"
	.string "Race the pass. No support.$"
```
Locked to exact pixel-map Glacier Pass with ice bridges connecting Iceveil to Stormpeak, snow gradients.

### Stormpeak City — competitive Nova race and building cluster stubs
```
StormpeakCity_EventScript_ClusterRaceV570::
	lockall
	msgbox StormpeakCity_Text_ClusterApproach, MSGBOX_DEFAULT
	msgbox StormpeakCity_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_STORMPEAK_RACE
	releaseall
	end

StormpeakCity_Text_NovaCompetitiveOnly:
	.string "Stormpeak City building clusters and central layout with red and blue roofs, residual interruptions near clusters.\n"
	.string "Race the city. No support.$"
```
Locked to exact pixel-map Stormpeak City northeast with red and blue roofs, central layout before the vortex.

### Additional specialized Gen 1-9 NPC Aces (v57.0)
- Ice/Flying Ace on Frostpeak multi-peak approaches (Articuno, Swanna, Mamoswine, Staraptor, Glaceon)
- Electric/Ice Ace near Stormpeak City clusters (Zapdos, Rotom, Electivire, Weavile, Magnezone)
- Rock/Ice Ace in Snowcrest Cave chambers (Tyranitar, Avalugg, Aerodactyl, Mamoswine, Gigalith)
- Flying/Electric Ace on Glacier Pass ice bridges (Zapdos, Staraptor, Electivire, Swanna, Magnezone)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at peak summits, cave chambers, ice bridges, and city clusters: no guidance or support.

### Journey-inspired QoL deepening (v57.0)
Intensity scaling and companion following extended to Frostpeak Mountains multi-peak snow density variations, Snowcrest Cave full multi-chamber ice formations, Glacier Pass ice bridges, Stormpeak City building clusters, and all prior residual sites. Eclipse Arena rematch notes for peaks, caves, bridges, and clusters, with following companions enabled near all refined landmarks including snow gradients and ice formations.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
