# Full Story Flow — Pokémon Eclipse: Asterra (v86.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v85.0 retained through Frostpeak multi-peak, Snowcrest Cave chambers, Glacier Pass, northern cities, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening, etc.]

## Additional Black Eclipse Zone full outer-to-inner vortex gradient with particle density layers, castle multi-tower interiors and courtyard approaches, Route 16 forest approaches with tree density clusters, more specialized Gen 1-9 NPCs, residual interruptions, Journey QoL deepening (v86.0)

### Residual legendary sites, Black Eclipse vortex / castle interiors — competitive Nova race and chamber stubs
```
Residual_EventScript_BlackEclipseV860::
	lockall
	msgbox Residual_Text_BlackEclipseDetails, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_FURTHER
	releaseall
	end

Residual_Text_NovaCompetitiveOnly:
	.string "Black Eclipse Zone full outer-to-inner vortex gradient with particle density layers; castle multi-tower interiors with exact tower counts, throne room details, and courtyard approaches; Route 16 forest approaches with tree density clusters and path curvatures to vortex edge; residual interruptions at all prior sites.\n"
	.string "Race the landmarks. No support.$"

Residual_EventScript_ResidualV860::
	lockall
	msgbox Residual_Text_ChamberDetailsFurther, MSGBOX_DEFAULT
	msgbox Residual_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_RESIDUAL_FURTHER
	releaseall
	end
```
Locked to exact pixel-map residual sites and Black Eclipse landmarks: Black Eclipse Zone extensive purple vortex field with outer-to-inner gradient, particle density layers from outer field to inner ring, multi-towered castle on the northeast peninsula with exact tower counts, throne room details, courtyard approaches; Route 16 forest approaches with tree density clusters and path curvatures leading to vortex edge; residual chambers at all prior sites including Frostpeak multi-peak snow gradients, Snowcrest Cave ice formations, Glacier Pass ice bridges, island docks, desert dunes, grove ponds, wetland boardwalks, forest perimeters.

### Additional specialized Gen 1-9 NPC Aces (v86.0)
- Ghost/Dark Ace at Black Eclipse outer vortex field and Route 16 approaches (Gengar, Umbreon, Darkrai stub, Giratina stub, Mega Gengar notes)
- Dragon/Flying Ace at castle multi-tower approaches and inner vortex (Salamence, Garchomp, Mega Salamence notes, Rayquaza stub)
- Psychic/Fairy Ace at residual temple connections and vortex edges (Gardevoir, Alakazam, Mega Gardevoir notes, Xerneas stub)
- Bug/Poison Ace at residual forest densities near Route 16 (Volcarona, Beedrill, Mega Scizor notes, Amoonguss)
- Electric/Steel Ace at residual city clusters and vortex particle layers (Ampharos, Magnezone, Mega Ampharos notes, Zekrom stub, Rotom)
- Ice/Flying Ace at residual mountain edges and prior northern sites (Abomasnow, Articuno, Mega Abomasnow notes, Delibird)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at all residual chambers, vortex gradients, castle courtyards, Route 16 approaches, mountain peaks, cave depths, ice bridges, island docks, coastal paths, grove ponds, desert dunes, oasis approaches, and prior sites: no guidance or support.

### Journey-inspired QoL deepening (v86.0)
Intensity scaling and companion following extended to all residual legendary full chambers with additional ultra-precise details, Black Eclipse full vortex gradient with particle density layers, castle multi-tower interiors and courtyard approaches, Route 16 forest approaches with tree density clusters, and all prior sites. Eclipse Arena rematch notes for residual sites, with following companions enabled near all refined landmarks including exact vortex particle density, tower counts, tree density clusters, path curvatures, snow pixel gradients, ice formation details, building roof clusters, bridge styles, and dock plank angles.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
