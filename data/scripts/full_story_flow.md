# Full Story Flow — Pokémon Eclipse: Asterra (v38.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v37.0 retained through Black Eclipse Zone full outer-to-inner vortex gradient and castle courtyard approaches, more specialized Gen 1-9 NPCs, residual Giratina interruptions, etc.]

## Tidefall Island and Mistral Isle full settlement interiors with precise dock plank angles and building clusters, more specialized Gen 1-9 NPCs, residual legendary interruptions, Journey QoL deepening (v38.0)

### Tidefall Island / Mistral Isle — competitive Nova race stubs
```
Tidefall_EventScript_SettlementInteriorsRaceV380::
	lockall
	msgbox Tidefall_Text_SettlementInteriorsApproaches, MSGBOX_DEFAULT
	msgbox Tidefall_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_TIDFALL_RACE
	releaseall
	end

Tidefall_Text_NovaCompetitiveOnly:
	.string "Tidefall Island southwest full settlement interiors with precise dock plank angles and building cluster counts, Mistral Isle isolated southeast full settlement interiors with building clusters and dock orientations.\n"
	.string "Race the islands. No support.$"
```
Locked to exact pixel-map Tidefall Island southwest dock and settlement, Mistral Isle isolated southeast dock and settlement.

### Additional specialized Gen 1-9 NPC Aces (v38.0)
- Water/Flying Ace on Tidefall Island docks and settlement interiors (Pelipper, Swanna, Gyarados, Corviknight, Skarmory)
- Rock/Ground Ace on Mistral Isle rocky settlement approaches and building clusters (Tyranitar, Rhyperior, Excadrill, Gigalith, Hippowdon)
- Fairy/Psychic Ace on island settlement interiors and residual sites near docks (Gardevoir, Alakazam, Togekiss, Espeon, Sylveon)
- Grass/Water Ace on island coastal paths and dock edges (Venusaur, Swampert, Ludicolo, Roserade, Toxicroak)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual island sites, dock approaches, and settlement interiors: no guidance or support.

### Journey-inspired QoL deepening (v38.0)
Intensity scaling and companion following extended to Tidefall Island full settlement interiors, Mistral Isle full settlement interiors, precise dock approaches, and all prior landmarks. Eclipse Arena rematch notes for islands, docks, residual sites, and residual legendary interruptions (especially island-tied legendaries), with following companions enabled near all refined landmarks including southwest and southeast island edges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
