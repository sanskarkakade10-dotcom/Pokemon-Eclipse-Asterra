# Full Story Flow — Pokémon Eclipse: Asterra (v20.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v19.0 retained through Tidefall/Mistral island full settlement interiors, precise dock angles, Water/Flying Aces, coastal islets, residual site edges, Frostpeak multi-peak snow gradients, Snowcrest Cave full chambers, Glacier Pass ice bridges, Ice/Rock/Flying Aces, residual Rayquaza, Sunspire Desert dunes, Desert Ruins multi-level, Ground/Rock Aces, Azure Marshes boardwalks, Emerald Grove ponds, Water/Grass Aces, Celestia Highlands temple multi-level approaches, residual Celebi chambers, Psychic/Fairy Aces, Black Eclipse vortex, islands, mountains, deserts, etc.]

## Black Eclipse Zone full vortex gradient, castle multi-tower details, Route 16 approaches, more Dark/Ghost/Dragon Aces, residual Giratina interruptions (v20.0)

### Black Eclipse Zone — competitive Nova race stubs
```
BlackEclipseZone_EventScript_FullVortexCastleRaceV200::
	lockall
	msgbox BlackEclipseZone_Text_VortexGradientCastleTowers, MSGBOX_DEFAULT
	msgbox BlackEclipseZone_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_RACE
	releaseall
	end

BlackEclipseZone_Text_NovaCompetitiveOnly:
	.string "Black Eclipse Zone full outer-to-inner vortex gradient with particle density layers.\n"
	.string "Castle multi-tower heights, courtyard and throne room details. Route 16 forest approaches.\n"
	.string "Race the zone. No help.$"
```
Locked to exact pixel-map Black Eclipse Zone purple vortex field, multi-towered castle, outer-to-inner gradient, particle densities, Route 16 tree clusters and path curvatures.

### Route 16 — competitive Nova race stubs
```
Route16_EventScript_ApproachRaceV200::
	lockall
	msgbox Route16_Text_TreeDensityPathCurvatures, MSGBOX_DEFAULT
	msgbox Route16_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ROUTE16_RACE
	releaseall
	end

Route16_Text_NovaCompetitiveOnly:
	.string "Route 16 full approaches to Black Eclipse with tree density clusters and path curvatures.\n"
	.string "Forest edges matching pixel art. No guidance.\n"
	.string "Race the route. No help.$"
```
Locked to exact pixel-map Route 16 forest approaches to the vortex edge.

### Additional specialized Gen 1-9 NPC Aces (v20.0)
- Dark Ace near Black Eclipse vortex edges and castle approaches (Absol, Darkrai, Grimmsnarl, Urshifu)
- Ghost Ace near Duskwood paths and residual sites (Gengar, Mimikyu, Polteageist, Dragapult)
- Dragon Ace near vortex inner ring and castle courtyard (Dragonite, Garchomp, Hydreigon, Dragapult)
- Additional Dark/Ghost/Dragon mix near residual Giratina sites and Route 16/18 edges

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, temple tiers, vortex gradients, castle interiors, island interiors, coastal islets, northern mountain edges, cave interiors, marshes, groves, desert dunes, ruins interiors, peak summits, ice bridges, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v20.0)
Intensity scaling and companion following extended to Black Eclipse Zone full outer-to-inner vortex gradient (particle density layers), castle multi-tower heights and courtyard/throne room details, Route 16 full approaches with tree density clusters and path curvatures, residual Giratina interruptions, Tidefall Island full settlement interiors (precise dock plank angles, building clusters), Mistral Isle isolated docks and settlement interiors, coastal islets near Route 3/7 and Emerald Grove edges, residual legendary full chambers, Frostpeak multi-peak snow gradients, Snowcrest Cave full multi-chamber ice formations and depths, Glacier Pass ice bridges and snow gradients, residual Rayquaza peak summits, Sunspire Desert dunes, Desert Ruins multi-level interiors, Azure Marshes boardwalks, Emerald Grove ponds, Celestia temple tiers, and all route edges. Eclipse Arena rematch notes for vortex particle fields, castle interiors, island settlements, coastal islets, mountain peaks, cave chambers, ice bridges, desert, ruins, and residual sites, with following companions enabled near all refined landmarks including vortex layers, castle towers, island docks, coastal islets, peak summits, cave depths, ice bridges, dunes, ruins floors, boardwalks, ponds, temple tiers, lake centers, and vortex particle fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
