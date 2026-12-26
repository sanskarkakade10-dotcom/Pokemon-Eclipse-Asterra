# Full Story Flow — Pokémon Eclipse: Asterra (v23.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v22.0 retained through Harbor City multi-building docks and industrial layouts, Route 3 full coastal path with lighthouse, Steel/Water Aces, residual interruptions, Aurora City forest-adjacent warm roofs, Route 14 full approaches, Fire/Flying/Normal Aces, residual Darkrai interruptions, Black Eclipse Zone full vortex gradient, castle multi-tower details, Route 16 approaches, Dark/Ghost/Dragon Aces, residual Giratina interruptions, Tidefall/Mistral island full settlement interiors, precise dock angles, Water/Flying Aces, coastal islets, residual site edges, Frostpeak multi-peak snow gradients, Snowcrest Cave full chambers, Glacier Pass ice bridges, Ice/Rock/Flying Aces, residual Rayquaza, Sunspire Desert dunes, Desert Ruins multi-level, Ground/Rock Aces, Azure Marshes boardwalks, Emerald Grove ponds, Water/Grass Aces, Celestia Highlands temple multi-level approaches, residual Celebi chambers, Psychic/Fairy Aces, etc.]

## Iceveil Town snow-adjacent homes, Glacier Pass full approaches, Route 13/15 northern edges, more Ice/Rock/Flying Aces, residual Rayquaza refinements (v23.0)

### Iceveil Town / Glacier Pass / Route 13 / Route 15 — competitive Nova race stubs
```
IceveilTown_EventScript_SnowHomesGlacierRoute13_15RaceV230::
	lockall
	msgbox IceveilTown_Text_SnowAdjacentHomesGlacierPass, MSGBOX_DEFAULT
	msgbox IceveilTown_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_ICEVEIL_GLACIER_ROUTE13_15_RACE
	releaseall
	end

IceveilTown_Text_NovaCompetitiveOnly:
	.string "Iceveil Town snow-adjacent building clusters and homes with precise snow gradients.\n"
	.string "Glacier Pass full ice bridge approaches and snow density variations.\n"
	.string "Route 13 Crystalwood/Glacier edge and Route 15 Frostpeak foothills with path curvatures.\n"
	.string "Race the area. No help.$"
```
Locked to exact pixel-map Iceveil Town snow-adjacent homes, Glacier Pass ice bridges, Route 13 northern Crystalwood edge, and Route 15 Frostpeak foothills.

### Additional specialized Gen 1-9 NPC Aces (v23.0)
- Ice Ace near Iceveil Town snow homes and Glacier Pass ice bridges (Abomasnow, Weavile, Mamoswine, Baxcalibur)
- Rock Ace near Route 15 foothills and Snowcrest Cave approaches (Tyranitar, Rhyperior, Gigalith, Stonjourner)
- Flying Ace near high mountain approaches and residual peak edges (Staraptor, Corviknight, Talonflame, Kilowattrel)
- Additional Ice/Rock/Flying mix near residual Rayquaza summits and northern mountain edges

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, temple tiers, vortex gradients, castle interiors, island interiors, coastal islets, northern mountain edges, cave interiors, marshes, groves, desert dunes, ruins interiors, peak summits, ice bridges, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v23.0)
Intensity scaling and companion following extended to Iceveil Town snow-adjacent building clusters and homes with precise snow gradients, Glacier Pass full ice bridge approaches and snow density variations, Route 13 Crystalwood/Glacier edge and Route 15 Frostpeak foothills with path curvatures, residual Rayquaza interruptions at peak summits, Harbor City multi-building docks and industrial layouts, Route 3 full coastal path, residual interruptions at coastal residual sites, Aurora City forest-adjacent warm roof building clusters, Route 14 full west-coast forest approaches, residual Darkrai interruptions, Black Eclipse Zone full outer-to-inner vortex gradient, castle multi-tower details, Route 16 full approaches, residual Giratina interruptions, Tidefall/Mistral island full settlement interiors, precise dock angles, coastal islets, residual legendary full chambers, Frostpeak multi-peak snow gradients, Snowcrest Cave full multi-chamber ice formations, Glacier Pass ice bridges, residual Rayquaza, Sunspire Desert dunes, Desert Ruins multi-level interiors, Azure Marshes boardwalks, Emerald Grove ponds, Celestia temple tiers, and all route edges. Eclipse Arena rematch notes for snow homes, ice bridges, foothills, dock industrial clusters, coastal paths, lighthouse approaches, warm roof clusters, forest approaches, vortex particle fields, castle interiors, island settlements, coastal islets, mountain peaks, cave chambers, ice bridges, desert, ruins, and residual sites, with following companions enabled near all refined landmarks including snow homes, ice bridges, foothills, docks, industrial zones, coastal paths, warm roofs, forest densities, vortex layers, castle towers, island docks, coastal islets, peak summits, cave depths, ice bridges, dunes, ruins floors, boardwalks, ponds, temple tiers, lake centers, and vortex particle fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
