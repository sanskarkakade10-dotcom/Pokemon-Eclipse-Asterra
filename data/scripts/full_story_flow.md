# Full Story Flow — Pokémon Eclipse: Asterra (v17.6)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v17.5 retained through Tidefall/Mistral island interiors, coastal islets, specialized Aces, residual chambers, Frostpeak multi-peak, Snowcrest Cave, Glacier Pass, Desert Ruins, Journey QoL deepening.]

## Black Eclipse Zone outer-to-inner vortex gradient, castle courtyard/throne room, more specialized Aces (v17.6)

### Black Eclipse Zone — competitive Nova race stubs
```
BlackEclipse_EventScript_VortexApproachRaceV176::
	lockall
	msgbox BlackEclipse_Text_VortexGradient, MSGBOX_DEFAULT
	msgbox BlackEclipse_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_BLACK_ECLIPSE_VORTEX_RACE
	releaseall
	end

BlackEclipse_Text_NovaCompetitiveOnly:
	.string "Black Eclipse outer-to-inner purple vortex gradient and particle layers.\n"
	.string "Castle courtyard and multi-tower approach. Residual Giratina at throne room.\n"
	.string "Route 16 forest approach. Race the vortex. No help.$"
```
Locked to exact pixel-map Black Eclipse Zone purple vortex outer field to inner ring/gradient, multi-tower castle courtyard and throne room residual site, Route 16 northern forest approach to the vortex edge, and surrounding purple mountain density.

### Additional specialized Gen 1-9 NPC Aces (v17.6)
- Dark Ace near Black Eclipse outer vortex field and Route 16 approach (Umbreon, Tyranitar, Kingambit)
- Ghost Ace near Duskwood edge and vortex particle layers (Gengar, Annihilape, Flutter Mane)
- Dragon Ace near castle courtyard and inner vortex (Dragonite, Garchomp, Baxcalibur)
- Additional Dark/Ghost/Dragon mix near Stormpeak City approaches and Twilight Town dusk paths

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, vortex gradients, castle interiors, island interiors, coastal islets, northern mountain edges, cave interiors, and remaining route edges: no guidance or support.

### Journey-inspired QoL deepening (v17.6)
Intensity scaling and companion following extended to Black Eclipse outer-to-inner vortex gradient (particle density layers), castle courtyard and throne room residual Giratina site, Route 16 forest approach, residual legendary full chambers, Frostpeak multi-peak summits, Snowcrest Cave full chambers, Glacier Pass ice bridges, Desert Ruins multi-level, Sunspire dunes, Tidefall/Mistral island interiors, coastal islets, and all route edges. Eclipse Arena rematch notes for vortex and castle sites, with following companions enabled near all refined landmarks including temple tiers, peak summits, lake centers, island docks, coastal islets, desert dunes, ice bridges, and vortex particle fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
