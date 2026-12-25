# Full Story Flow — Pokémon Eclipse: Asterra (v18.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v17.9 retained through Sunspire Desert dunes, Desert Ruins multi-level, Ground/Rock Aces, Azure Marshes boardwalks, Emerald Grove ponds, Water/Grass Aces, Celestia Highlands temple multi-level approaches, residual Celebi chambers, Psychic/Fairy Aces, Black Eclipse vortex, islands, mountains, deserts, etc.]

## Frostpeak multi-peak, Snowcrest Cave full chambers, Glacier Pass ice bridges, more specialized Aces (v18.0)

### Frostpeak Mountains — competitive Nova race stubs
```
FrostpeakMountains_EventScript_MultiPeakRaceV180::
	lockall
	msgbox FrostpeakMountains_Text_SnowGradientsPeaks, MSGBOX_DEFAULT
	msgbox FrostpeakMountains_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_FROSTPEAK_RACE
	releaseall
	end

FrostpeakMountains_Text_NovaCompetitiveOnly:
	.string "Frostpeak Mountains multi-peak snow density variations and distinct peak shapes.\n"
	.string "Residual Rayquaza summits nearby. Route 15 approaches.\n"
	.string "Race the peaks. No help.$"
```
Locked to exact pixel-map Frostpeak multi-peak snow gradients, distinct peak shapes, snow density, and Route 15/Glacier Pass approaches.

### Snowcrest Cave — competitive Nova race stubs
```
SnowcrestCave_EventScript_FullChambersRaceV180::
	lockall
	msgbox SnowcrestCave_Text_MultiChamberIce, MSGBOX_DEFAULT
	msgbox SnowcrestCave_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_SNOWCREST_RACE
	releaseall
	end

SnowcrestCave_Text_NovaCompetitiveOnly:
	.string "Snowcrest Cave full multi-chamber ice formations and depths.\n"
	.string "Ice bridges and snow gradients. No guidance.\n"
	.string "Race the caves. No help.$"
```
Locked to exact pixel-map Snowcrest Cave entrance, multi-chamber ice formations, depths, and northern mountain connections.

### Glacier Pass — competitive Nova race stubs
```
GlacierPass_EventScript_IceBridgesRaceV180::
	lockall
	msgbox GlacierPass_Text_IceBridgesSnow, MSGBOX_DEFAULT
	msgbox GlacierPass_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_GLACIER_PASS_RACE
	releaseall
	end

GlacierPass_Text_NovaCompetitiveOnly:
	.string "Glacier Pass ice bridges and snow gradients.\n"
	.string "Connects Frostpeak and Stormpeak. Residual sites nearby.\n"
	.string "Race the pass. No help.$"
```
Locked to exact pixel-map Glacier Pass ice bridges, snow gradients, and mountain connections.

### Additional specialized Gen 1-9 NPC Aces (v18.0)
- Ice Ace near Frostpeak multi-peak summits and Route 15 (Abomasnow, Avalugg, Glaceon, Frosmoth)
- Rock Ace near Snowcrest Cave chambers and Glacier Pass (Tyranitar, Gigalith, Lycanroc, Stonjourner)
- Flying Ace near peak approaches and Stormpeak edges (Staraptor, Corviknight, Talonflame, Noivern)
- Additional Ice/Rock/Flying mix near residual Rayquaza peak sites and northern mountain edges

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, temple tiers, vortex gradients, castle interiors, island interiors, coastal islets, northern mountain edges, cave interiors, marshes, groves, desert dunes, ruins interiors, peak summits, ice bridges, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v18.0)
Intensity scaling and companion following extended to Frostpeak multi-peak snow gradients (density variations, peak shapes), Snowcrest Cave full multi-chamber ice formations and depths, Glacier Pass ice bridges and snow gradients, residual Rayquaza peak summits, residual legendary full chambers, Sunspire Desert dunes, Desert Ruins multi-level interiors, Azure Marshes boardwalks, Emerald Grove ponds, Tidefall/Mistral island interiors, coastal islets, Celestia temple tiers, Black Eclipse vortex particle fields, and all route edges. Eclipse Arena rematch notes for mountain peaks, cave chambers, ice bridges, desert, ruins, and residual sites, with following companions enabled near all refined landmarks including peak summits, cave depths, ice bridges, dunes, ruins floors, boardwalks, ponds, temple tiers, lake centers, island docks, coastal islets, and vortex particle fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
