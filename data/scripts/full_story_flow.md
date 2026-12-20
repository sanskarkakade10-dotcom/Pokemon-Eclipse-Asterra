# Full Story Flow — Pokémon Eclipse: Asterra (v13.2)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v13.1 retained through residual chambers, island interiors, rematches, Eclipse Arena, and mid-game highlights.]

## Residual legendary full chambers, island interiors, specialized NPCs, and remaining landmarks (v13.2)

### Celestia temple inner tiers — refined (Celebi residual site)
```
CelestiaTemple_EventScript_InnerTiersV13::
	lockall
	msgbox CelestiaTemple_Text_ExactStairCount, MSGBOX_DEFAULT
	msgbox CelestiaTemple_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_CELESTIA_INNER_CHAMBERS
	releaseall
	end

CelestiaTemple_Text_NovaCompetitiveOnly:
	.string "Temple stairs. Exact count. Multi-tier.\n"
	.string "I still won't guide you. Rivalry only.$"
```
Competitive Nova race locked to multi-level temple approaches, stair density, and surrounding highland tree clusters on the official pixel map.

### Frostpeak multi-peak summits — refined (Rayquaza residual)
```
Frostpeak_EventScript_PeakSummitsV13::
	lockall
	msgbox Frostpeak_Text_SnowPixelGradients, MSGBOX_DEFAULT
	msgbox Frostpeak_Text_NovaRaceOnly, MSGBOX_DEFAULT
	setflag FLAG_FROSTPEAK_SUMMITS
	releaseall
	end

Frostpeak_Text_NovaRaceOnly:
	.string "Frostpeak peaks. Distinct shapes, snow\n"
	.string "pixel gradients. Beat me first. No help.$"
```
Nova interruption with pure competitive dialogue; no support, healing, or travel companionship.

### Duskwood lake center (Darkrai) and Crystalwood lake depths (Celebi)
Similar pret-style stubs with exact lake center coordinates, boardwalk densities, edge paths, tree coverage matching pixel art, and Nova races: "Lake center. Still not helping." / "Crystalwood depths. Rivalry only."

### Desert Ruins lowest levels and Black Eclipse castle throne room + inner vortex
```
BlackEclipse_EventScript_ThroneInnerVortexV13::
	lockall
	msgbox BlackEclipse_Text_VortexParticleLayers, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaNoAlliance, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_INNER
	releaseall
	end

BlackEclipse_Text_NovaNoAlliance:
	.string "Inner vortex. Particle density layers.\n"
	.string "No alliance. Pure competition.$"
```

### Tidefall / Mistral island settlement interiors — expanded
```
Tidefall_EventScript_SettlementInteriorV13::
	lock
	faceplayer
	msgbox Tidefall_Text_DockPlankAngles, MSGBOX_DEFAULT
	msgbox Tidefall_Text_NovaIslandRace, MSGBOX_DEFAULT
	release
	end

Tidefall_Text_NovaIslandRace:
	.string "Island docks. Precise plank angles.\n"
	.string "Building clusters. I race you here.\n"
	.string "I don't travel with you.$"
```
Building clusters, dock orientations, and lighthouse placements locked to the official pixel map image. Identical pattern for Mistral Isle.

### Specialized Gen 1-9 NPC Aces (expanded)
- Psychic Ace near Celestia temple stairs (mixed Gen 1-9 Psychic team)
- Rock Ace near Desert Ruins dune approaches
- Ice Ace near Frostpeak foothills / Snowcrest Cave entrance
- Electric Ace near Stormpeak City building clusters
- Dark Ace near Duskwood lake edge paths
- Fairy / Ghost / Dragon Aces on island interiors and residual site edges
- Bug / Flying / Water / Grass / Ground / Steel / Fire / Poison / Normal Aces distributed across remaining routes and landmarks

All teams use Gen 1-9 species. Competitive Nova races interrupt residual legendary encounters at exact landmarks.

### Additional landmark Nova races (v13.2 refinements)
- Remaining route edges (Routes 5/6/8/9/10/13/14/15/18) with Gen 1-9 NPC Aces
- Emerald Grove full pond network refinements and Desert Ruins multi-level dune approaches
- Glacier Pass ice bridges and Snowcrest Cave full multi-chamber depths
- Route 19 full coastal path (Twilight → Azure Marshes → Harbor) with lighthouse/dock/boardwalk details
- Gym interior rematches with Journey-inspired Intensity scaling
- Route 12 central river bridges with exact plank styles and river conduit positions
- Celestia Highlands temple multi-level approaches with stair counts matching pixel art
- Additional expansions for Tidefall/Mistral dock angles and Black Eclipse vortex gradient transitions

All character sprites original. Pokémon sprites exclusively from pokesprite + PokéAPI bulk. Map design fully adapted from the official Asterra Region pixel map image. Continues original Eclipse Cycle, strictly competitive non-supportive Nova, Gen 1-9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL from journey-v1.0.3.gba.
