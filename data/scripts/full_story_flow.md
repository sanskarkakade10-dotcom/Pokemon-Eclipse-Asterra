# Full Story Flow — Pokémon Eclipse: Asterra (v26.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v25.0 retained through Duskwood full paths, Twilight Town dusk-palette buildings and lighthouse approaches, Route 18/19 full approaches, more Dark/Ghost/Poison Aces, residual Darkrai refinements, Seabreeze City lighthouse and coastal building approaches, Route 11 full coastal path, Verdant Forest lake boardwalks, Crystalwood Forest lake perimeter, Water/Grass/Bug Aces, residual Celebi refinements, Iceveil Town snow-adjacent homes, Glacier Pass full approaches, Route 13/15 northern edges, Ice/Rock/Flying Aces, residual Rayquaza refinements, Harbor City multi-building docks and industrial layouts, Route 3 full coastal path with lighthouse, Steel/Water Aces, residual interruptions, Aurora City forest-adjacent warm roofs, Route 14 full approaches, Fire/Flying/Normal Aces, residual Darkrai interruptions, Tidefall/Mistral island full settlement interiors, precise dock angles, Water/Flying Aces, coastal islets, residual site edges, Frostpeak multi-peak snow gradients, Snowcrest Cave full chambers, Glacier Pass ice bridges, Ice/Rock/Flying Aces, residual Rayquaza, Sunspire Desert dunes, Desert Ruins multi-level, Ground/Rock Aces, Azure Marshes boardwalks, Emerald Grove ponds, Water/Grass Aces, Celestia Highlands temple multi-level approaches, residual Celebi chambers, Psychic/Fairy Aces, etc.]

## Black Eclipse Zone full outer-to-inner vortex gradient and castle multi-tower details, Route 16 full approaches, more Dark/Ghost/Dragon Aces, residual Giratina refinements (v26.0)

### Black Eclipse Zone / Route 16 — competitive Nova race stubs
```
BlackEclipse_EventScript_FullVortexCastleRoute16RaceV260::
	lockall
	msgbox BlackEclipse_Text_FullVortexCastleRoute16, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_VORTEX_CASTLE_ROUTE16_RACE
	releaseall
	end

BlackEclipse_Text_NovaCompetitiveOnly:
	.string "Black Eclipse Zone full outer-to-inner vortex gradient with particle density layers and castle multi-tower heights and courtyard/throne room details.\n"
	.string "Route 16 full approaches with tree density clusters and path curvatures to the vortex edge.\n"
	.string "Race the area. No help.$"
```
Locked to exact pixel-map Black Eclipse purple vortex gradient, castle multi-tower details, and Route 16 forest approaches.

### Additional specialized Gen 1-9 NPC Aces (v26.0)
- Dark Ace near Black Eclipse outer vortex field and Route 16 approaches (Umbreon, Houndoom, Hydreigon, Mabosstiff)
- Ghost Ace near vortex particle layers and castle outer walls (Gengar, Chandelure, Spiritomb, Annihilape)
- Dragon Ace near inner vortex gradient and castle courtyard (Dragonite, Salamence, Garchomp, Baxcalibur)
- Additional Dark/Ghost/Dragon mix near residual Giratina throne room and inner vortex

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, temple tiers, vortex gradients, castle interiors, island interiors, coastal islets, northern mountain edges, cave interiors, marshes, groves, desert dunes, ruins interiors, peak summits, ice bridges, dusk paths, lake centers, lighthouse approaches, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v26.0)
Intensity scaling and companion following extended to Black Eclipse Zone full outer-to-inner vortex gradient with particle density layers and castle multi-tower heights and courtyard/throne room details, Route 16 full approaches with tree density clusters and path curvatures, residual Giratina interruptions at castle throne room and inner vortex, Duskwood full edge paths and lake approaches with precise tree density clusters and path curvatures, Twilight Town dusk-palette building orientations and lighthouse approaches with exact building cluster details, Route 18 full Duskwood-to-Twilight paths and Route 19 coastal extensions with lighthouse and boardwalk details, residual Darkrai interruptions at Duskwood lake center and residual sites, Seabreeze City lighthouse and coastal building approaches with precise dock and building cluster details, Route 11 full coastal path with lighthouse approaches and path curvatures, Verdant Forest central lake boardwalks through thick tree densities, Crystalwood Forest large lake northern perimeter with boardwalk densities, residual Celebi interruptions at Celestia temple inner chambers, Iceveil Town snow-adjacent building clusters and homes with precise snow gradients, Glacier Pass full ice bridge approaches and snow density variations, Route 13 Crystalwood/Glacier edge and Route 15 Frostpeak foothills with path curvatures, residual Rayquaza interruptions at peak summits, Harbor City multi-building docks and industrial layouts, Route 3 full coastal path, residual interruptions at coastal residual sites, Aurora City forest-adjacent warm roof building clusters, Route 14 full west-coast forest approaches, residual Darkrai interruptions, Tidefall/Mistral island full settlement interiors, precise dock angles, coastal islets, residual legendary full chambers, Frostpeak multi-peak snow gradients, Snowcrest Cave full multi-chamber ice formations, Glacier Pass ice bridges, residual Rayquaza, Sunspire Desert dunes, Desert Ruins multi-level interiors, Azure Marshes boardwalks, Emerald Grove ponds, Celestia temple tiers, and all route edges. Eclipse Arena rematch notes for vortex layers, castle towers, route approaches, dusk paths, lake edges, dusk buildings, lighthouse approaches, coastal extensions, boardwalks, forest densities, and residual sites, with following companions enabled near all refined landmarks including vortex particle fields, castle courtyards, route forest edges, dusk paths, lake centers, dusk building clusters, lighthouse docks, coastal paths, forest boardwalks, lake perimeters, snow homes, ice bridges, foothills, docks, industrial zones, coastal paths, warm roofs, forest densities, island docks, coastal islets, peak summits, cave depths, ice bridges, dunes, ruins floors, boardwalks, ponds, temple tiers, lake centers, and vortex particle fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
