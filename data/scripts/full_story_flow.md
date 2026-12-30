# Full Story Flow — Pokémon Eclipse: Asterra (v68.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v67.0 retained through Tidefall Island and Mistral Isle settlement interiors with precise dock angles and building clusters, more specialized Water/Flying/Grass/Bug Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Black Eclipse Zone full vortex gradient, multi-tower castle approaches, courtyard, and residual throne room, more specialized Dark/Ghost/Dragon Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v68.0)

### Black Eclipse Zone — competitive Nova race and vortex/castle stubs
```
BlackEclipse_EventScript_VortexRaceV680::
	lockall
	msgbox BlackEclipse_Text_VortexGradient, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_RACE
	releaseall
	end

BlackEclipse_Text_NovaCompetitiveOnly:
	.string "Black Eclipse Zone full purple vortex gradient from outer field to inner ring, multi-tower castle approaches, courtyard, and residual throne room.\n"
	.string "Race the vortex and castle. No support.$"

BlackEclipse_EventScript_CastleApproachV680::
	lockall
	msgbox BlackEclipse_Text_MultiTower, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_CASTLE_APPROACH
	releaseall
	end
```
Locked to exact pixel-map Black Eclipse Zone extensive purple vortex field surrounding multi-towered castle on the northeast peninsula, gradient layers, courtyard, and throne room residual.

### Additional specialized Gen 1-9 NPC Aces (v68.0)
- Dark/Ghost Ace on outer vortex field (Gastly, Haunter, Gengar, Umbreon, Honchkrow)
- Ghost/Dragon Ace near castle courtyard (Misdreavus, Mismagius, Dragonite, Garchomp, Hydreigon)
- Dragon/Dark Ace on multi-tower approaches (Dratini, Dragonair, Dragonite, Absol, Darkrai stub)
- Ghost/Psychic Ace in residual throne room (Gengar, Alakazam, Mega Alakazam notes, Chandelure, Aegislash)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at vortex gradient, castle approaches, courtyard, and residual throne room: no guidance or support.

### Journey-inspired QoL deepening (v68.0)
Intensity scaling and companion following extended to Black Eclipse Zone full vortex gradient, multi-tower castle approaches, courtyard, and residual throne room, and all prior residual sites. Eclipse Arena rematch notes for the zone, with following companions enabled near all refined landmarks including vortex particle density and multi-tower heights.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
