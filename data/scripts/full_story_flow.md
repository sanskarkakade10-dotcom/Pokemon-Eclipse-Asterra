# Full Story Flow — Pokémon Eclipse: Asterra (v47.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v46.0 retained through Azure Marshes boardwalk network, Route 19 coastal path refinements, Harbor City docks/lighthouse, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, etc.]

## Crystalwood Forest large central lake, Route 12 central river bridges to Celestia, Celestia Highlands multi-tier temple, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v47.0)

### Crystalwood Forest / Route 12 / Celestia Highlands — competitive Nova race and residual stubs
```
Crystalwood_EventScript_LakeRaceV470::
	lockall
	msgbox Crystalwood_Text_LakeRiverTemple, MSGBOX_DEFAULT
	msgbox Crystalwood_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_CRYSTALWOOD_RACE
	releaseall
	end

Crystalwood_Text_NovaCompetitiveOnly:
	.string "Crystalwood Forest large central blue lake with boardwalk densities and heavy tree cover, Route 12 central river bridges with refined wooden and stone plank styles approaching Celestia stairs, Celestia Highlands multi-tier temple with exact stair counts and dense highland trees.\n"
	.string "Race the lake perimeter and temple stairs. No support.$"
```
Locked to exact pixel-map Crystalwood large central lake, Route 12 river crossings and highland approaches, Celestia multi-level temple exterior matching Gym 3, residual legendary interruptions at lake depths and temple inner chambers.

### Additional specialized Gen 1-9 NPC Aces (v47.0)
- Grass/Psychic Ace on Crystalwood Forest lake perimeter and highland approaches (Serperior, Leafeon, Alakazam, Gardevoir, Celebi)
- Water/Psychic Ace on Route 12 river bridges and Crystalwood lake edges (Starmie, Slowbro, Lapras, Toxapex, Suicune)
- Psychic/Fairy Ace on Celestia Highlands temple stairs and multi-tier approaches (Espeon, Sylveon, Hatterene, Indeedee, Mewtwo)
- Dragon/Psychic Ace on residual temple inner chambers and lake depths (Latios, Latias, Hydreigon, Dragapult, Rayquaza)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual Crystalwood lake centers/depths, Route 12 bridges, Celestia temple tiers, and legendary chamber sites: no guidance or support.

### Journey-inspired QoL deepening (v47.0)
Intensity scaling and companion following extended to Crystalwood Forest large central lake and boardwalks, Route 12 central river bridges and highland stairs, Celestia Highlands multi-tier temple, residual legendary lake depths and temple inner chambers, and all prior landmarks. Eclipse Arena rematch notes for endgame highland zones, residual sites, and residual legendary interruptions, with following companions enabled near all refined landmarks including lake densities, bridge plank orientations, and temple stair counts.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
