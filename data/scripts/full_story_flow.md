# Full Story Flow — Pokémon Eclipse: Asterra (v17.3)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v17.2 retained through remaining coastal islets, more Aces, residual chambers, island interiors, Journey QoL deepening.]

## Desert Ruins multi-level and Sunspire dunes, more specialized Aces (Water/Grass/Fire/Ground), Journey QoL deepening (v17.3)

### Desert Ruins multi-level interiors and Sunspire Desert dunes — competitive Nova race stubs
```
Desert_EventScript_RuinsDunesRaceV173::
	lockall
	msgbox Desert_Text_RuinsDunes, MSGBOX_DEFAULT
	msgbox Desert_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_DESERT_RUINS_DUNES_RACE
	releaseall
	end

Desert_Text_NovaCompetitiveOnly:
	.string "Desert Ruins multi-level: stair counts, lowest floors, surrounding dunes.\n"
	.string "Sunspire Desert full dune patterns, oasis approaches, path curvatures.\n"
	.string "Race me the dunes. No help. Beat me.$"
```
Locked to exact pixel-map Desert Ruins multi-level temple interiors (stair counts, lowest floors) and Sunspire Desert dune patterns with oasis approaches near Mirage Town and Route 4.

### Additional specialized Gen 1-9 NPC Aces (v17.3)
- Water Ace near Azure Marshes boardwalks / Route 19 (Swampert, Greninja, Blastoise)
- Grass Ace near Verdant Forest lake / Emerald Grove ponds (Sceptile, Rillaboom, Venusaur)
- Fire Ace near Aurora City warm roofs / Route 14 (Charizard, Cinderace, Arcanine)
- Ground Ace near Sunspire Desert dunes / Desert Ruins (Garchomp, Excadrill, Hippowdon)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, island interiors, coastal islets, desert sites, remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v17.3)
Intensity scaling and companion following extended to Desert Ruins multi-level interiors (stair counts, lowest floors), Sunspire Desert full dune patterns and oasis approaches, residual legendary full chambers, Tidefall/Mistral expanded interiors, remaining coastal islets, and all route edges. Eclipse Arena rematch notes for desert sites and residual landmarks, with following companions enabled near all refined landmarks including temple tiers, peak summits, lake centers, island docks, coastal islets, and desert dunes.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
