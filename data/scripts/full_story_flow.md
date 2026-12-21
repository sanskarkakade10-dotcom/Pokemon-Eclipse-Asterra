# Full Story Flow — Pokémon Eclipse: Asterra (v14.5)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v14.4 retained through Tidefall/Mistral interiors, Sunspire Desert approaches, residual interruptions, additional Aces.]

## Route 1 central river bridges, all 8 gym interiors, residual chambers, additional NPCs (v14.5)

### Route 1 — detailed central river bridges with wooden and stone plank styles
```
Route1_EventScript_BridgeRaceV145::
	lockall
	msgbox Route1_Text_Bridges, MSGBOX_DEFAULT
	msgbox Route1_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE1_BRIDGE_RACE
	releaseall
	end

Route1_Text_NovaCompetitiveOnly:
	.string "Route 1 bridges. Wooden and stone planks.\n"
	.string "Multiple crossings south of Eclipse Haven.\n"
	.string "Race me across them. No help. Beat me.$"
```
Locked to Route 1 central river multiple distinct bridge crossings with wooden and stone styles on the official pixel map.

### All 8 gym interiors — detailed competitive Nova races locked to building exteriors
- Aurelia (Eclipse Haven, blue civic): Nova races the interior platforms, strictly competitive.
- Maren (Seabreeze, lighthouse): race the elevated floors matching exterior lighthouse.
- Solene (Celestia, temple): multi-tier stair races matching exterior stairs.
- Kael (Harbor, docks): industrial interior races matching dock plank styles.
- Frost (Iceveil, snow homes): interior snow-themed races.
- Vesper (Stormpeak, mountain clusters): elevated interior races.
- Liora (Twilight, purple + lighthouse): dusk-palette interior races.
- Helios (Aurora, warm roofs): forest-adjacent interior races.
Nova: "Gym interiors. Matching exteriors. No support. Prove you can beat me inside too."

### Residual legendary site chambers — ultra-precise refinements
- Celebi: exact stair counts in Celestia temple inner tiers.
- Rayquaza: snow pixel gradients and distinct peak shapes on Frostpeak summits.
- Darkrai: lake center depths and edge path densities in Duskwood.
- Giratina: vortex particle layers and throne room details in Black Eclipse castle.
Competitive Nova interruptions at exact chamber landmarks: no guidance.

### Additional specialized Gen 1-9 NPC Aces
- Steel Ace near Harbor docks (Metagross, Corviknight, Archaludon)
- Fairy Ace near Celestia temple (Gardevoir, Tinkaton, Flutter Mane)
- Ghost Ace near Duskwood lake (Gengar, Annihilape, Gholdengo)
- Dragon Ace near Black Eclipse vortex (Dragonite, Garchomp, Baxcalibur)
- Rock Ace near Snowcrest Cave (Tyranitar, Gigalith, Iron Boulder)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, gym interiors, and Route 1 bridges: no guidance or support.

### Journey-inspired QoL deepening
Intensity scaling and companion following extended to Route 1 bridges, all 8 gym interiors, and residual legendary chambers. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including bridges and interiors.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
