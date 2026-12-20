# Full Story Flow — Pokémon Eclipse: Asterra (v12.9)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v12.8 retained through rematches, Eclipse Arena, residual interruptions, and mid-game highlights.]

## Residual legendary full chambers and island interiors (v12.9)

### Celestia temple inner tiers (Celebi residual site)
```
CelestiaTemple_EventScript_InnerTiers::
	lockall
	msgbox CelestiaTemple_Text_StairCount, MSGBOX_DEFAULT
	msgbox CelestiaTemple_Text_NovaInterruption, MSGBOX_DEFAULT
	setflag FLAG_CELESTIA_INNER_CHAMBERS
	releaseall
	end

CelestiaTemple_Text_NovaInterruption:
	.string "Temple stairs. Exact count. I still\n"
	.string "won't guide you to the residual.$"
```
Competitive Nova race locked to multi-level temple approaches and stair density on the official pixel map.

### Frostpeak multi-peak summits (Rayquaza residual)
```
Frostpeak_EventScript_PeakSummits::
	lockall
	msgbox Frostpeak_Text_SnowGradient, MSGBOX_DEFAULT
	msgbox Frostpeak_Text_NovaRace, MSGBOX_DEFAULT
	setflag FLAG_FROSTPEAK_SUMMITS
	releaseall
	end

Frostpeak_Text_NovaRace:
	.string "Frostpeak peaks. Distinct shapes, snow\n"
	.string "pixel gradients. Beat me first.$"
```
Nova interruption with pure competitive dialogue; no support.

### Duskwood lake center (Darkrai) and Crystalwood lake depths (Celebi)
Similar pret-style stubs with exact lake center coordinates, boardwalk densities, edge paths, and Nova races: "Lake center. Still not helping." / "Crystalwood depths. Rivalry only."

### Desert Ruins lowest levels and Black Eclipse castle throne room + inner vortex
```
BlackEclipse_EventScript_ThroneInnerVortex::
	lockall
	msgbox BlackEclipse_Text_VortexLayers, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaNoAlliance, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_INNER
	releaseall
	end

BlackEclipse_Text_NovaNoAlliance:
	.string "Inner vortex. Particle density.\n"
	.string "No alliance. Pure competition.$"
```

### Tidefall / Mistral island settlement interiors
```
Tidefall_EventScript_SettlementInterior::
	lock
	faceplayer
	msgbox Tidefall_Text_DockAngles, MSGBOX_DEFAULT
	msgbox Tidefall_Text_NovaIslandRace, MSGBOX_DEFAULT
	release
	end

Tidefall_Text_NovaIslandRace:
	.string "Island docks. Precise plank angles.\n"
	.string "I race you here. I don't travel with you.$"
```
Building clusters and dock orientations locked to the official pixel map image. Identical pattern for Mistral Isle.

### Additional landmark Nova races
- Remaining route edges (Routes 5/6/8/9/10/13/14/15/18) with Gen 1-9 NPC Aces
- Emerald Grove pond network refinements and Desert Ruins dune approaches
- Glacier Pass ice bridges and Snowcrest Cave chamber approaches

All character sprites original. Pokémon sprites exclusively from pokesprite + PokéAPI bulk. Map design fully adapted from the official Asterra Region pixel map image. Continues original Eclipse Cycle, strictly competitive non-supportive Nova, Gen 1-9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL from journey-v1.0.3.gba.
