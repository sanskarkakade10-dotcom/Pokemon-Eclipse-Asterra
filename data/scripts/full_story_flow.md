# Full Story Flow — Pokémon Eclipse: Asterra (v94.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v93.0 retained through Tidefall/Mistral island settlements, Sunspire Desert dunes/oasis, Desert Ruins multi-level, Emerald Grove ponds, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional Azure Marshes full boardwalk network, Route 19 coastal path refinements, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v94.0)

### Residual / mid-game landmark competitive Nova races and chamber stubs
```
Residual_EventScript_MarshesCoastalV940::
	lockall
	msgbox Residual_Text_MarshesCoastalDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_MARSHES_COASTAL_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Azure Marshes full boardwalk network and wetland densities; Route 19 full coastal path linking Twilight Town, Azure Marshes, and Harbor City with precise lighthouse, dock, and boardwalk details; residual interruptions at all prior sites.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV940::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and marsh/coastal landmarks: Azure Marshes full boardwalk network (wetland densities, pond connections, small bridges off the central river, path curvatures through marshes); Route 19 full coastal path (linking Twilight Town dusk buildings and lighthouse, through Azure Marshes boardwalks, to Harbor City industrial docks and lighthouse with precise dock plank styles and building clusters); residual chambers at all prior sites including Tidefall/Mistral islands, Sunspire Desert dunes/oasis, Desert Ruins multi-level, Emerald Grove ponds, Aurora roofs, Iceveil homes, Stormpeak clusters, Duskwood paths, Route 12 bridges, Celestia temple, Harbor docks, islands, Snowcrest, Frostpeak, Black Eclipse vortex/castle, Crystalwood, Glacier Pass.

### Additional specialized Gen 1-9 NPC Aces (v94.0)
- Water/Grass Ace at Azure Marshes boardwalk network and residual wetland edges (Ludicolo, Venusaur, Mega Venusaur notes, Swampert)
- Ground/Water Ace at Route 19 coastal path and marsh approaches (Gastrodon, Quagsire, Mega Swampert notes, Whiscash)
- Flying/Water Ace at Route 19 lighthouse approaches and coastal islets (Pelipper, Swanna, Mega Altaria notes, Wingull)
- Bug/Water Ace at residual marsh boardwalks and forest edges (Surskit, Yanma, Mega Beedrill notes, Accelgor)
- Fairy/Grass Ace at residual grove and marsh edges (Whimsicott, Roserade, Mega Gardevoir notes, Comfey)
- Steel/Water Ace at residual Harbor dock and coastal industrial edges (Empoleon, Aggron, Mega Aggron notes, Metagross)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, marsh boardwalks, coastal paths, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v94.0)
Intensity scaling and companion following extended to Azure Marshes full boardwalk network, Route 19 full coastal path, and all prior residual legendary full chambers with additional ultra-precise details. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact boardwalk densities, dock plank styles, lighthouse placements, wetland path curvatures, building cluster densities, dune patterns, pond bridge styles, tree density clusters, roof color counts, snow density gradients, vortex particle density, and temple exterior matching Gym 3.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
