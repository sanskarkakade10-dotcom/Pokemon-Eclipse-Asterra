# Full Story Flow — Pokémon Eclipse: Asterra (v50.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v49.0 retained through Route 16 Black Eclipse approach forests and outer purple vortex field, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Black Eclipse Zone castle approach and inner purple vortex, competitive Nova races, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v50.0)

### Black Eclipse Zone / castle approach and inner vortex — competitive Nova race and residual stubs
```
BlackEclipse_EventScript_CastleApproachRaceV500::
	lockall
	msgbox BlackEclipse_Text_CastleVortexApproach, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACKECLIPSE_RACE
	releaseall
	end

BlackEclipse_Text_NovaCompetitiveOnly:
	.string "Black Eclipse Zone castle approach with purple vortex gradient layers leading to the inner vortex and castle courtyard, residual Giratina interruptions at the inner vortex and castle entrance.\n"
	.string "Race the castle approach and inner vortex. No support.$"
```
Locked to exact pixel-map Black Eclipse Zone purple castle approach (vortex particle density layers, gradient from outer to inner), castle courtyard and entrance, residual legendary interruptions at inner vortex and castle sites.

### Additional specialized Gen 1-9 NPC Aces (v50.0)
- Dragon/Ghost Ace on Black Eclipse castle approach and inner vortex (Giratina, Dragapult, Chandelure, Hydreigon, Eternatus)
- Dark/Dragon Ace on inner vortex field and castle courtyard (Yveltal, Tyranitar, Garchomp, Umbreon, Giratina)
- Ghost/Poison Ace on residual inner vortex and castle entrance (Gengar, Toxicroak, Mimikyu, Skuntank, Eternatus)
- Psychic/Dark Ace on castle approach paths and vortex layers (Mewtwo, Houndoom, Alakazam, Malamar, Giratina)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual inner vortex, castle courtyard, and legendary chamber sites: no guidance or support.

### Journey-inspired QoL deepening (v50.0)
Intensity scaling and companion following extended to Black Eclipse Zone castle approach with purple vortex gradient layers and particle density, inner vortex and castle courtyard, residual legendary inner vortex and castle sites, and all prior landmarks. Eclipse Arena rematch notes for endgame castle zones, residual sites, and residual legendary interruptions, with following companions enabled near all refined landmarks including vortex particle layers, castle courtyards, and path approaches.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
