# Full Story Flow — Pokémon Eclipse: Asterra (v17.0)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v16.9 retained through Black Eclipse Zone vortex gradient and castle courtyard, Route 16 full path, Ghost/Dragon/Electric Aces, residual refinements.]

## Elite Four interiors, gym rematch events, remaining route edges, island full interiors, residual refinements (v17.0)

### Elite Four interiors — Resonance / Amplification / Catalyst / Eclipse Core competitive Nova race stubs
```
League_EventScript_E4InteriorsRaceV170::
	lockall
	msgbox League_Text_E4Interiors, MSGBOX_DEFAULT
	msgbox League_Text_NovaCompetitiveOnly, MSGBOX_DEFAULT
	setflag FLAG_E4_INTERIORS_RACE
	releaseall
	end

League_Text_NovaCompetitiveOnly:
	.string "Elite Four interiors: Resonance, Amplification, Catalyst, Eclipse Core chambers.\n"
	.string "Locked to League building on the pixel map. Multi-level approaches.\n"
	.string "Race me the chambers. No help. Beat me.$"
```
Locked to Pokémon League building on the official pixel map.

### Gym rematch events for all 8 leaders
- Aurelia (Eclipse Haven / Grass-Fire-Water mix), Maren (Seabreeze / Flying), Solene (Celestia / Psychic), Kael (Harbor / Steel), Frost (Iceveil / Ice), Vesper (Stormpeak / Electric), Liora (Twilight / Dark), Helios (Aurora / Fire).
- Competitive Nova interruptions at each gym exterior and interior: no support or guidance.

### Remaining route edge refinements and Tidefall/Mistral full interiors
- Routes 6/7/8/9/10/13/14/15/18/19: path curvatures, bridge styles, forest densities, coastal docks, desert edges, mountain approaches.
- Tidefall Island and Mistral Isle: full settlement interiors, precise dock plank angles, building clusters, small bridges.
Competitive Nova races at exact landmarks: no help.

### Residual legendary chamber refinements (v17.0)
- Celebi: Crystalwood lake depths with refined boardwalk densities and island links, exact stair counts.
- Rayquaza: Frostpeak multi-peak summits with exact snow pixel gradients and peak shapes.
- Darkrai: Duskwood lake center with dusk-palette path orientations and lake edge paths.
- Giratina: Black Eclipse castle throne room + inner vortex particle density layers, refined with courtyard transitions and multi-tower heights.
Competitive Nova interruptions at exact refined landmarks: no guidance.

### Additional specialized Gen 1-9 NPC Aces (v17.0)
- Bug Ace near Verdant Forest / Emerald Grove (Scizor, Volcarona, Lokix)
- Fairy Ace near Celestia Highlands / Twilight approaches (Gardevoir, Tinkaton, Flutter Mane)
- Ghost Ace near Duskwood lake edge / Route 16 approach (Gengar, Mimikyu, Flutter Mane)
- Dragon Ace near Black Eclipse vortex edge / Stormpeak approaches (Dragonite, Garchomp, Baxcalibur)

All teams mix Gen 1-9; levels scaled; independent of the player. Competitive Nova interruptions at residual chambers, E4 interiors, gym rematches, route edges, island interiors: no guidance or support.

### Journey-inspired QoL deepening (v17.0)
Intensity scaling and companion following extended to Elite Four interiors, all gym rematch sites, remaining route edges (including Routes 6-10, 13-15, 18-19), Tidefall/Mistral full settlement interiors, residual legendary full chambers with refined stair counts / snow gradients / vortex layers / lake centers, and remaining edges. Eclipse Arena rematch notes for all gyms, E4, and Champion Nova, with following companions enabled near all sites including League approaches, island docks, and vortex outer fields.

Continues original Eclipse Cycle story. Map fully adapted from provided official Asterra Region pixel map image. Pokémon sprites via pokesprite + PokéAPI bulk. Original character sprites required. Overlay remains limited-renames data-first for green Build GBA.
