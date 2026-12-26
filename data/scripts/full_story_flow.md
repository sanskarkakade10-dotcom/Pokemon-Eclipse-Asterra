# Full Story Flow — Pokémon Eclipse: Asterra (v28.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v27.0 retained through Route 17 full Celestia temple multi-level approaches with exact stair counts and tree densities, deeper residual Celebi chambers, more Psychic/Fairy Aces, Black Eclipse Zone full outer-to-inner vortex gradient with particle density layers and castle multi-tower heights and courtyard/throne room details, Route 16 full approaches with tree density clusters and path curvatures, more specialized Gen 1-9 NPC Aces (Dark, Ghost, Dragon), residual Giratina interruptions at castle throne room and inner vortex, etc.]

## Black Eclipse Zone full vortex gradient refinements (particle density layers, multi-tower heights), deeper residual Giratina chambers, more Dark/Ghost/Dragon Aces, Journey QoL deepening (v28.0)

### Black Eclipse Zone — competitive Nova race stubs
```
BlackEclipseZone_EventScript_FullVortexRefinementRaceV280::
	lockall
	msgbox BlackEclipseZone_Text_FullVortexRefinement, MSGBOX_DEFAULT
	msgbox BlackEclipseZone_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_VORTEX_REFINEMENT_RACE
	releaseall
	end

BlackEclipseZone_Text_NovaCompetitiveOnly:
	.string "Black Eclipse Zone full outer-to-inner vortex gradient with refined particle density layers and castle multi-tower heights.\n"
	.string "Deeper residual Giratina chambers in the throne room and inner vortex.\n"
	.string "Race the area. No help.$"
```
Locked to exact pixel-map Black Eclipse purple vortex gradient, particle density layers, castle multi-tower heights, courtyard, and throne room.

### Additional specialized Gen 1-9 NPC Aces (v28.0)
- Dark Ace near Black Eclipse outer vortex edges and Route 16 approaches (Umbreon, Tyranitar, Hydreigon, Grimmsnarl)
- Ghost Ace near inner vortex particle fields and castle courtyard (Gengar, Chandelure, Mimikyu, Polteageist)
- Dragon Ace near residual Giratina chambers and throne room (Dragonite, Salamence, Garchomp, Dragapult)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, vortex gradients, castle interiors, temple tiers, highland paths, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v28.0)
Intensity scaling and companion following extended to Black Eclipse Zone full vortex gradient refinements with particle density layers and multi-tower heights, deeper residual Giratina chambers, Route 17 full Celestia temple multi-level approaches with exact stair counts and tree densities, and all prior landmarks. Eclipse Arena rematch notes for vortex layers, castle towers, residual chambers, temple stairs, highland paths, and residual sites, with following companions enabled near all refined landmarks including vortex particle fields, castle courtyards, throne rooms, temple multi-tiers, and route edges.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
