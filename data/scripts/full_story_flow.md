# Full Story Flow — Pokémon Eclipse: Asterra (v17.2)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v17.1 retained through deeper residual chambers, island interiors, more Aces, Journey QoL deepening.]

## Remaining coastal islets, more specialized Aces (Fairy/Ghost/Dragon/Bug), Journey QoL deepening (v17.2)

### Remaining coastal islets and small islands — competitive Nova race stubs
```
Coastal_EventScript_IsletsRaceV172::
	lockall
	msgbox Coastal_Text_Islets, MSGBOX_DEFAULT
	msgbox Coastal_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_COASTAL_ISLETS_RACE
	releaseall
	end

Coastal_Text_NovaCompetitiveOnly:
	.string "Coastal islets: small islands near Route 3, Route 7, and Emerald Grove edges.\n"
	.string "Precise dock plank angles, sparse building clusters, path curvatures.\n"
	.string "Race me the islets. No help. Beat me.$"
```
Locked to exact pixel-map coastal islets (near Route 3/7, Emerald Grove southern edges) with dock angles and sparse settlements.

### Additional specialized Gen 1-9 NPC Aces (v17.2)
- Fairy Ace near Celestia Highlands / Route 17 (Tinkaton, Gardevoir, Clefable)
- Ghost Ace near Duskwood lake edge / Twilight Town (Gengar, Annihilape, Dragapult)
- Dragon Ace near Black Eclipse vortex edge / Route 16 (Garchomp, Baxcalibur, Hydreigon)
- Bug Ace near Verdant Forest / Route 1 (Scizor, Volcarona, Lokix)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, island interiors, coastal islets, remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v17.2)
Intensity scaling and companion following extended to remaining coastal islets (precise dock angles, sparse clusters), residual legendary full chambers, Tidefall/Mistral expanded interiors, and all route edges. Eclipse Arena rematch notes for coastal sites and residual landmarks, with following companions enabled near all refined landmarks including temple tiers, peak summits, lake centers, island docks, and coastal islets.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
