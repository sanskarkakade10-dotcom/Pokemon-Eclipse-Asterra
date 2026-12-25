# Full Story Flow — Pokémon Eclipse: Asterra (v21.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v20.0 retained through Black Eclipse Zone full vortex gradient, castle multi-tower details, Route 16 approaches, Dark/Ghost/Dragon Aces, residual Giratina interruptions, Tidefall/Mistral island full settlement interiors, precise dock angles, Water/Flying Aces, coastal islets, residual site edges, Frostpeak multi-peak snow gradients, Snowcrest Cave full chambers, Glacier Pass ice bridges, Ice/Rock/Flying Aces, residual Rayquaza, Sunspire Desert dunes, Desert Ruins multi-level, Ground/Rock Aces, Azure Marshes boardwalks, Emerald Grove ponds, Water/Grass Aces, Celestia Highlands temple multi-level approaches, residual Celebi chambers, Psychic/Fairy Aces, Black Eclipse vortex, islands, mountains, deserts, etc.]

## Aurora City forest-adjacent warm roofs, Route 14 full approaches, more Fire/Flying/Normal Aces, residual Darkrai interruptions (v21.0)

### Aurora City / Route 14 — competitive Nova race stubs
```
AuroraCity_EventScript_WarmRoofsRoute14RaceV210::
	lockall
	msgbox AuroraCity_Text_ForestAdjacentWarmRoofs, MSGBOX_DEFAULT
	msgbox AuroraCity_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_AURORA_ROUTE14_RACE
	releaseall
	end

AuroraCity_Text_NovaCompetitiveOnly:
	.string "Aurora City forest-adjacent warm roof building clusters.\n"
	.string "Route 14 full west-coast forest approaches with path curvatures and tree densities.\n"
	.string "Race the area. No help.$"
```
Locked to exact pixel-map Aurora City west-coast warm roofs surrounded by forests and Route 14 forest approaches.

### Additional specialized Gen 1-9 NPC Aces (v21.0)
- Fire Ace near Aurora City warm roofs and Route 14 edges (Arcanine, Charizard, Incineroar, Cinderace)
- Flying Ace near coastal forests and Aurora approaches (Pidgeot, Staraptor, Corviknight, Talonflame)
- Normal Ace near forest edges and residual sites (Snorlax, Slaking, Indeedee, Ursaluna)
- Additional Fire/Flying/Normal mix near residual Darkrai sites and Duskwood lake edges

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, temple tiers, vortex gradients, castle interiors, island interiors, coastal islets, northern mountain edges, cave interiors, marshes, groves, desert dunes, ruins interiors, peak summits, ice bridges, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v21.0)
Intensity scaling and companion following extended to Aurora City forest-adjacent warm roof building clusters, Route 14 full west-coast forest approaches with path curvatures and tree densities, residual Darkrai interruptions at Duskwood lake edges, Black Eclipse Zone full outer-to-inner vortex gradient (particle density layers), castle multi-tower heights and courtyard/throne room details, Route 16 full approaches with tree density clusters and path curvatures, residual Giratina interruptions, Tidefall Island full settlement interiors (precise dock plank angles, building clusters), Mistral Isle isolated docks and settlement interiors, coastal islets near Route 3/7 and Emerald Grove edges, residual legendary full chambers, Frostpeak multi-peak snow gradients, Snowcrest Cave full multi-chamber ice formations and depths, Glacier Pass ice bridges and snow gradients, residual Rayquaza peak summits, Sunspire Desert dunes, Desert Ruins multi-level interiors, Azure Marshes boardwalks, Emerald Grove ponds, Celestia temple tiers, and all route edges. Eclipse Arena rematch notes for warm roof clusters, forest approaches, vortex particle fields, castle interiors, island settlements, coastal islets, mountain peaks, cave chambers, ice bridges, desert, ruins, and residual sites, with following companions enabled near all refined landmarks including warm roofs, forest densities, vortex layers, castle towers, island docks, coastal islets, peak summits, cave depths, ice bridges, dunes, ruins floors, boardwalks, ponds, temple tiers, lake centers, and vortex particle fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
