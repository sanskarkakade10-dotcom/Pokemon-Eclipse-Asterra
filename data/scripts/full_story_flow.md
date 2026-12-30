# Full Story Flow — Pokémon Eclipse: Asterra (v65.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v64.0 retained through Duskwood full paths and lake edges, Route 16/18 Black Eclipse and Twilight approaches, more specialized Dark/Ghost/Poison Gen 1-9 NPCs, residual interruptions (esp. Darkrai), Journey QoL deepening, etc.]

## Black Eclipse Zone full outer-to-inner vortex gradient, multi-tower castle courtyard and throne room, Route 16 refinements, more specialized Dark/Ghost/Dragon/Psychic Gen 1-9 NPCs, residual interruptions (esp. Giratina), Journey QoL deepening (v65.0)

### Black Eclipse Zone — competitive Nova race and vortex/castle stubs
```
BlackEclipse_EventScript_VortexGradientRaceV650::
	lockall
	msgbox BlackEclipse_Text_OuterVortex, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_RACE
	releaseall
	end

BlackEclipse_Text_NovaCompetitiveOnly:
	.string "Black Eclipse Zone full outer-to-inner vortex gradient, multi-tower castle courtyard and throne room approaches, residual interruptions at vortex layers and castle.\n"
	.string "Race the vortex. No support.$"

BlackEclipse_EventScript_CastleApproachRaceV650::
	lockall
	msgbox BlackEclipse_Text_MultiTower, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_CASTLE
	releaseall
	end
```
Locked to exact pixel-map Black Eclipse Zone with extensive purple vortex field, multi-towered castle, outer-to-inner gradient, courtyard, and Route 16 forest approaches.

### Additional specialized Gen 1-9 NPC Aces (v65.0)
- Dark/Ghost Ace on outer vortex field (Gastly, Gengar, Umbreon, Spiritomb, Darkrai)
- Ghost/Dragon Ace near multi-tower approaches (Haunter, Dragapult, Giratina, Flutter Mane, Pecharunt)
- Dragon/Dark Ace in castle courtyard (Gible, Gabite, Garchomp, Hydreigon, Dragapult)
- Psychic/Dark Ace near throne room approaches (Abra, Kadabra, Alakazam, Malamar, Mewtwo)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at vortex layers, courtyard, throne room, and Route 16 approaches: no guidance or support.

### Journey-inspired QoL deepening (v65.0)
Intensity scaling and companion following extended to Black Eclipse Zone full vortex gradient, multi-tower castle, Route 16 refinements, and all prior residual sites. Eclipse Arena rematch notes for the vortex field and castle, with following companions enabled near all refined landmarks including precise vortex particle density, tower counts, and courtyard transitions.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
