# Full Story Flow — Pokémon Eclipse: Asterra (v17.7)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v17.6 retained through Black Eclipse outer-to-inner vortex gradient, castle courtyard/throne room residual Giratina, Dark/Ghost/Dragon Aces, Tidefall/Mistral island interiors, coastal islets, residual chambers, Frostpeak multi-peak, Snowcrest Cave, Glacier Pass, Desert Ruins, Journey QoL deepening.]

## Celestia Highlands temple multi-level approaches, residual Celebi chambers, more specialized Aces (v17.7)

### Celestia Highlands — competitive Nova race stubs
```
CelestiaHighlands_EventScript_TempleApproachRaceV177::
	lockall
	msgbox CelestiaHighlands_Text_TempleTiers, MSGBOX_DEFAULT
	msgbox CelestiaHighlands_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_CELESTIA_TEMPLE_RACE
	releaseall
	end

CelestiaHighlands_Text_NovaCompetitiveOnly:
	.string "Celestia Highlands temple multi-level approaches and stair counts.\n"
	.string "Inner chambers residual Celebi. Route 17 path to temple stairs.\n"
	.string "Race the tiers. No help.$"
```
Locked to exact pixel-map Celestia Highlands temple multi-tier stairs, building cluster, surrounding tree density, Route 17 highland approach paths, and residual legendary site chambers.

### Additional specialized Gen 1-9 NPC Aces (v17.7)
- Psychic Ace near Celestia Highlands temple stairs and Route 17 (Alakazam, Gardevoir, Indeedee)
- Fairy Ace near temple inner approaches and highlands edges (Clefable, Togekiss, Flutter Mane)
- Additional Psychic/Fairy mix near Eclipse Haven river approaches and Verdant Forest edges

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, temple tiers, vortex gradients, castle interiors, island interiors, coastal islets, northern mountain edges, cave interiors, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v17.7)
Intensity scaling and companion following extended to Celestia Highlands temple multi-level approaches (exact stair counts, tier densities), residual Celebi inner chambers, Route 17 paths, Black Eclipse outer-to-inner vortex gradient (particle density layers), castle courtyard and throne room residual Giratina site, residual legendary full chambers, Frostpeak multi-peak summits, Snowcrest Cave full chambers, Glacier Pass ice bridges, Desert Ruins multi-level, Sunspire dunes, Tidefall/Mistral island interiors, coastal islets, and all route edges. Eclipse Arena rematch notes for temple and residual sites, with following companions enabled near all refined landmarks including temple tiers, peak summits, lake centers, island docks, coastal islets, desert dunes, ice bridges, and vortex particle fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
