# Full Story Flow — Pokémon Eclipse: Asterra (v13.5)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v13.4 retained through Route 1 bridges, residual chambers, island interiors, rematches, Eclipse Arena, mid-game highlights, Route 5 edges, gym interiors, and specialized Aces.]

## Route 12 / Route 17 refinements and residual expansions (v13.5)

### Route 12 — central river bridges and highland approach competitive Nova race
```
Route12_EventScript_HighlandApproachV13_5::
	lockall
	msgbox Route12_Text_BridgeToTempleStairs, MSGBOX_DEFAULT
	msgbox Route12_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE12_HIGHLAND_RACE
	releaseall
	end

Route12_Text_NovaCompetitiveOnly:
	.string "River bridges into highland stairs.\n"
	.string "Wooden planks to temple tiers. I race you.\n"
	.string "No shared items. Pure competition.$"
```
Locked to multiple bridges across the central river and multi-tier temple stairs visible on the official pixel map.

### Route 17 — Celestia temple multi-level approaches
Competitive Nova race on temple stair approaches: exact tier counts, surrounding highland tree density. Nova: "Temple stairs. Count them yourself. Beat me."

### Island dock and settlement interiors — Tidefall / Mistral expansions
- Tidefall: precise dock plank angles, small settlement building clusters, coastal islet nearby.
- Mistral: isolated island dock orientation, hill path, settlement roof styles matching pixel art.
Competitive Nova interruptions at dock approaches: "Dock angles. I won't guide you. Race me."

### Residual legendary chambers — further refinements
- Celestia temple: inner tier stair counts and multi-level chamber layouts.
- Frostpeak: multi-peak snow pixel gradients and distinct peak shapes at summits.
- Duskwood / Crystalwood: lake center / depth coordinates with boardwalk densities.
- Desert Ruins: lowest level multi-room layouts and surrounding dune patterns.
- Black Eclipse: throne room + inner vortex particle density layers and outer-to-inner gradient.

Competitive Nova: "Exact coordinates. Figure it out. Then beat me."

### Additional specialized Gen 1-9 NPC Aces
- Psychic Ace near Celestia temple stairs (Alakazam, Gardevoir, Indeedee)
- Ice Ace near Frostpeak foothills (Abomasnow, Froslass, Baxcalibur)
- Rock Ace in Glacier Pass (Tyranitar, Gigalith, Iron Thorns)
- Dragon Ace near Black Eclipse vortex edge (Dragonite, Garchomp, Baxcalibur)
- Bug Ace in Verdant Forest (Scizor, Volcarona, Lokix)

All teams mix Gen 1-9; levels scaled; independent of the player.

### Journey-inspired QoL deepening
Intensity scaling and companion following extended to Route 12 bridges, temple approaches, island docks, and residual site edges. Eclipse Arena rematch notes for gyms and E4.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
