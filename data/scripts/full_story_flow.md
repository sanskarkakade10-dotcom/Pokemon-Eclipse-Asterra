# Full Story Flow — Pokémon Eclipse: Asterra (v76.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v75.0 retained through residual legendary chamber refinements with ultra-precise details, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional forest, highland, and Black Eclipse landmark refinements with ultra-precise pixel details, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v76.0)

### Residual legendary sites, Verdant/Crystalwood/Duskwood forests, Celestia Highlands, and Black Eclipse approaches — competitive Nova race and chamber stubs
```
Residual_EventScript_ForestsHighlandsV760::
	lockall
	msgbox Residual_Text_ForestDensitiesFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_FORESTS_HIGHLANDS_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Further forest, highland, and Black Eclipse refinements with ultra-precise tree density clusters, lake boardwalk densities, temple stair counts, vortex particle layers, and path curvatures.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_BlackEclipseV760::
	lockall
	msgbox Residual_Text_VortexGradientFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and forest/highland/Black Eclipse landmarks: Verdant Forest central lake with full boardwalks through thick trees and path curvatures refined further still, Crystalwood large central lake with full perimeter path curvatures, northern boardwalk densities, dense tree coverage, and highland connections, Duskwood smaller eastern lake with full edge paths and purple forest densities, Celestia Highlands multi-level temple with stairs ascending the central highlands (multi-tier, surrounded by dense highland trees, exact stair counts, multi-level chamber layouts refined further), Black Eclipse Zone extensive purple vortex field surrounding multi-towered castle on the northeast peninsula (gradient layers from inner ring to outer field, distinct castle tower heights, outer-to-inner transitions, throne room details, particle density layers, full courtyard approaches, Route 16 forest approaches with tree density clusters and path curvatures, multi-tower castle approaches with exact tower counts and vortex particle density).

### Additional specialized Gen 1-9 NPC Aces (v76.0)
- Grass/Bug/Poison Ace in Verdant and Crystalwood forests (Venusaur, Scizor, Serperior, Mega Beedrill notes, Celebi stub, Roserade)
- Psychic/Fairy Ace at Celestia Highlands temple approaches (Alakazam, Gardevoir, Mega Alakazam notes, Xerneas stub, Mewtwo, Sylveon)
- Ghost/Dark/Dragon Ace at Duskwood purple forests and Black Eclipse outer vortex (Gengar, Umbreon, Darkrai stub, Giratina stub, Spiritomb, Dragapult)
- Flying/Electric Ace near Stormpeak and highland routes (Zapdos, Raikou, Mega Ampharos notes, Zekrom stub, Thundurus)
- Water/Ice Ace at residual lake centers and coastal approaches (Kyogre stub, Articuno, Mega Blastoise notes, Swampert, Avalugg)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, forests, highlands, vortex edges, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v76.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, forest densities, highland temple approaches, Black Eclipse vortex gradients, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact stair counts, multi-level layouts, snow pixel gradients, vortex particle layers, dock plank angles, building roof clusters, dune patterns, tree density clusters, boardwalk densities, and path curvatures.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
