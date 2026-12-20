# Full Story Flow — Pokémon Eclipse: Asterra (v12.8)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

[Full content from v12.7 retained through residual interruptions and mid-game highlights.]

## Post-game expansion (v12.8) — Rematches, Eclipse Arena, residual chambers

### Gym rematches (all 8)
```
EclipseHaven_Gym_EventScript_AureliaRematch::
	lock
	faceplayer
	msgbox EclipseHaven_Text_AureliaRematch, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_LEADER_AURELIA_REMATCH, EclipseHaven_Text_AureliaPre, EclipseHaven_Text_AureliaPost
	msgbox EclipseHaven_Text_RematchComplete, MSGBOX_DEFAULT
	setflag FLAG_AURELIA_REMATCH
	release
	end
```
Similar stubs for Maren, Solene, Kael, Frost, Vesper, Liora, Helios rematches. Teams remain mixed Gen 1-9 with higher levels. Competitive Nova interrupts outside each gym with non-supportive commentary locked to building exteriors.

### Elite Four rematches
```
EliteFour_EventScript_ResonanceRematch::
	lockall
	msgbox EliteFour_Text_ResonanceRematch, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_E4_RESONANCE_REMATCH, EliteFour_Text_ResonancePre, EliteFour_Text_ResonancePost
	setflag FLAG_E4_1_REMATCH
	releaseall
	end
```
Identical pattern for Amplification, Catalyst, Eclipse Core. Themes stay Resonance (Mega), Amplification (Dynamax/Gigantamax), Catalysts (Z-Moves), Eclipse Core. Nova races the player between rooms with pure competitive dialogue.

### Eclipse Arena (Journey-inspired)
```
EclipseArena_EventScript_Entry::
	lock
	faceplayer
	msgbox EclipseArena_Text_IntensityScaling, MSGBOX_DEFAULT
	msgbox EclipseArena_Text_CompanionFollowing, MSGBOX_DEFAULT
	setflag FLAG_ECLIPSE_ARENA_UNLOCKED
	release
	end

EclipseArena_Text_IntensityScaling:
	.string "The Arena adapts Intensity to your\n"
	.string "team strength. Companion follows.\p"
	.string "No free wins. Nova watches from\n"
	.string "the stands—still not helping.$"
```
Open-world style navigation aids and following companion active. Competitive Nova commentary at Arena edges locked to Black Eclipse outer vortex field.

### Deeper residual legendary chambers
- **Celebi / Crystalwood lake**: Perimeter boardwalk density, exact plank styles, lake center path. Nova race: "Crystalwood depths. I still won't guide you."
- **Rayquaza / Frostpeak summits**: Multi-peak snow pixel gradients, distinct peak shapes, ice bridges. Nova: "Frostpeak peaks. Beat me before the legend."
- **Darkrai / Duskwood lake center**: Edge paths, lake center exact coordinates, dusk-palette tree density. Nova: "Duskwood lake center. Pure rivalry."
- **Giratina / Black Eclipse castle**: Outer vortex gradient → courtyard → throne room → inner vortex layers (particle density). Nova: "Inner vortex. No alliance."

### Additional landmark Nova races
- Emerald Grove full pond network (southern green grove ponds, small bridges, dense tree coverage)
- Desert Ruins multi-level interiors and surrounding dune patterns
- Route 19 full coastal path (Twilight → Azure Marshes → Harbor City lighthouse/dock/boardwalk details)
- Tidefall / Mistral island settlement interiors (precise dock plank angles, building clusters)

All character sprites original. Pokémon sprites exclusively from pokesprite + PokéAPI bulk. Map design fully adapted from the official Asterra Region pixel map image. Continues original Eclipse Cycle, strictly competitive non-supportive Nova, Gen 1-9, Eclipse Mega/Dynamax/Z, Journey-inspired QoL.
