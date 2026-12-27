# Full Story Flow — Pokémon Eclipse: Asterra (v41.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v40.0 retained through Sunspire Desert full dune patterns and oasis approaches, Mirage Town desert-edge building clusters, Desert Ruins multi-level temple interiors, more specialized Gen 1-9 NPCs, residual interruptions, etc.]

## Black Eclipse Zone outer-to-inner vortex gradient, castle approach and courtyard, Umbra confrontation refinements, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v41.0)

### Black Eclipse Zone — competitive Nova race and Umbra stubs
```
BlackEclipse_EventScript_VortexGradientRaceV410::
	lockall
	msgbox BlackEclipse_Text_VortexGradientCastleApproach, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_RACE
	releaseall
	end

BlackEclipse_Text_NovaCompetitiveOnly:
	.string "Black Eclipse Zone outer-to-inner vortex gradient, purple particle density, castle courtyard and approach paths, throne room foreshadow.\n"
	.string "Race the vortex. No support.$"
```
Locked to exact pixel-map Black Eclipse Zone purple vortex layers, outer field to inner castle, courtyard approaches, Route 16 forest approach, residual Giratina/Darkrai sites.

### Additional specialized Gen 1-9 NPC Aces (v41.0)
- Dark/Ghost Ace on Black Eclipse outer vortex field and Route 16 approaches (Umbreon, Houndoom, Spiritomb, Chandelure, Yveltal)
- Dragon/Dark Ace on castle approach and courtyard (Gyarados, Dragonite, Hydreigon, Dragapult, Eternatus)
- Psychic/Ghost Ace on residual legendary sites near vortex (Alakazam, Gengar, Cresselia, Lunala, Giratina)
- Fairy/Dark Ace on vortex edge and residual interruptions (Gardevoir, Hatterene, Grimmsnarl, Flutter Mane, Darkrai)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual vortex gradient, castle courtyard, and legendary sites: no guidance or support.

### Journey-inspired QoL deepening (v41.0)
Intensity scaling and companion following extended to Black Eclipse Zone full vortex gradient, castle approaches, residual sites, Route 16, and all prior landmarks. Eclipse Arena rematch notes for endgame zones, residual sites, and residual legendary interruptions, with following companions enabled near all refined landmarks including vortex layers and castle stairs.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
