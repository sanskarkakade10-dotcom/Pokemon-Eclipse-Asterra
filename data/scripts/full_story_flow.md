# Full Story Flow — Pokémon Eclipse: Asterra (v9.9)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

## Opening — Aster Haven
```
AsterHaven_EventScript_LyraIntro::
	msgbox AsterHaven_Text_LyraWelcome, MSGBOX_DEFAULT
	call Asterra_StarterGenerationMenu
	msgbox AsterHaven_Text_ChooseYourPath, MSGBOX_DEFAULT
	closemessage
	end

AsterHaven_EventScript_NovaChallenge::
	msgbox AsterHaven_Text_NovaCompetitive, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_NOVA_1, AsterHaven_Text_NovaPre, AsterHaven_Text_NovaPost
	msgbox AsterHaven_Text_NovaLeaves, MSGBOX_DEFAULT
	setflag FLAG_NOVA_1_DEFEATED
	end
```

## Route 1 → Eclipse Haven (Gym 1 / Aurelia)
Detailed competitive Nova race on Route 1 bridge; wild encounters Gen 1 mix; Gym 1 battle with Water-type team.

## Mid-game highlights (v9.9 expansion)
- **Verdant Forest central lake full boardwalk perimeter**: Grass-focused Nova challenge with Gen 4-9 team; multiple Bug Catchers and Grass Aces with mixed Gen 1-9 along the boardwalks.
- **Azure Marshes complete boardwalk and pond network**: Water/Grass competitive Nova races; Water Aces and marsh explorers with Gen 1-9 teams.
- **Crystalwood Forest large irregular lake full perimeter paths**: Mixed Gen 5-9 Nova race; Psychic and Grass Aces nearby.
- **Duskwood eastern lake edge and surrounding paths**: Dark/Ghost competitive Nova; Dark and Ghost Aces with Gen 1-9.
- **Glacier Pass complete interior path from Iceveil to Stormpeak**: Expanded Ice-type Nova races through the full pass; Ice Aces and boarders.
- **Snowcrest Cave entrance and multi-chamber depths**: Ice competitive Nova with residual legendary foreshadow; Ice Aces inside.
- **Frostpeak Mountains multi-peak approaches and snow fields**: High-level Ice/Flying Nova challenges; Ice and Flying Aces.
- **Black Eclipse Zone inner purple vortex ring and multi-towered castle courtyard approach**: Dark/Ghost competitive Nova with Gen 8-9 team; Umbra foreshadow, no alliance.
- **Tidefall Island and Mistral Isle full settlement interiors and dock areas**: Late-game competitive Nova with Gen 7-9 teams; island settlers and Aces.
- **Celestia Highlands temple stairs**: Solene (Psychic) foreshadow; competitive Nova race on multi-level stairs; Psychic NPCs and Aces.
- **Additional specialized Aces**: Named trainers of all types (Psychic, Rock, Ice, Electric, Dark, Fairy, Ghost, Dragon, Bug, Flying, Water, Grass, Ground, Steel, Fire, Poison, Normal) locked to official pixel map landmarks with progressive Gen 1-9 mixed teams.
- **v9.9 additions**: Ultra-precise competitive Nova races inside residual legendary full site chambers (Celestia temple inner multi-tier chambers with exact stair counts matching map pixel clusters, Frostpeak peak summits with detailed snow pixel gradients and distinct peak shapes, Duskwood lake center, Crystalwood lake depths, Desert Ruins lowest multi-level floors with dune patterns, Black Eclipse castle throne room and inner vortex particle density layers) and expanded Tidefall/Mistral island settlement interiors with precise dock plank angles, building roof color clusters, and path layouts matching the official pixel map; more specialized Gen 1-9 NPCs (Fairy, Ghost, Dragon, Bug, Flying Aces) on these sites and remaining edges; Journey QoL deepening for following companions near all residual chambers and island interiors. Additional route bridge refinements on Routes 1/2/12/19.

## Additional competitive Nova races (v9.9)
[Previous sections from earlier versions retained as-is for continuity.]

- **New v9.9**: Residual legendary site full chambers — competitive Nova interruptions with commentary at exact pixel landmarks: Celestia temple inner chambers and multi-tier interiors (stair counts and temple tree density matching map), Frostpeak multi-peak snow density variations and summits, Duskwood lake center and surrounding purple forest paths, Crystalwood lake depths and perimeter, Desert Ruins lowest multi-level floors, Black Eclipse castle throne room and inner vortex. No support offered.
- **New v9.9**: Tidefall Island and Mistral Isle full settlement interiors — late competitive Nova races with Water/Flying/Gen 1-9 teams matching island building clusters, precise dock plank angles, and roof color counts from the official map.
- **New v9.9**: Refined path details through remaining route edges, small coastal islets, gym interiors (matching exteriors), desert dune approaches, and bridge plank styles for consistent competitive Nova placement.

## Endgame — Elite Four & Champion Nova
```
EliteFour_EventScript_Resonance::
	msgbox EliteFour_Text_ResonanceTheme, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_E4_RESONANCE, EliteFour_Text_ResonancePre, EliteFour_Text_ResonancePost
	setflag FLAG_E4_1_DEFEATED
	end

EliteFour_EventScript_Amplification::
	msgbox EliteFour_Text_AmplificationTheme, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_E4_AMPLIFICATION, EliteFour_Text_AmplificationPre, EliteFour_Text_AmplificationPost
	setflag FLAG_E4_2_DEFEATED
	end

EliteFour_EventScript_Catalyst::
	msgbox EliteFour_Text_CatalystTheme, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_E4_CATALYST, EliteFour_Text_CatalystPre, EliteFour_Text_CatalystPost
	setflag FLAG_E4_3_DEFEATED
	end

EliteFour_EventScript_EclipseCore::
	msgbox EliteFour_Text_EclipseCoreTheme, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_E4_ECLIPSE_CORE, EliteFour_Text_EclipseCorePre, EliteFour_Text_EclipseCorePost
	setflag FLAG_E4_4_DEFEATED
	end

Champion_EventScript_NovaFinal::
	msgbox Champion_Text_NovaCompetitiveFinal, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_NOVA_CHAMPION, Champion_Text_NovaPre, Champion_Text_NovaPost
	msgbox Champion_Text_NovaLeavesNoSupport, MSGBOX_DEFAULT
	setflag FLAG_NOVA_CHAMPION_DEFEATED
	end
```

## Black Eclipse Zone & Umbra
```
BlackEclipse_EventScript_UmbraApproach::
	msgbox BlackEclipse_Text_UmbraCompetitive, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_UMBRA, BlackEclipse_Text_UmbraPre, BlackEclipse_Text_UmbraPost
	msgbox BlackEclipse_Text_EclipseCycleEnds, MSGBOX_DEFAULT
	setflag FLAG_UMBRA_DEFEATED
	end
```

## Post-game (expanded v9.9)
Residual legendary encounters locked to landmarks:
- Celebi residual near Crystalwood Forest lake (time-based or post-Champion; Nova competitive commentary if encountered nearby on the perimeter paths, boardwalks, lake depths, or inner chambers).
- Rayquaza residual above Frostpeak Mountains peaks (competitive Nova interruption on multi-peak approaches, summits, snow density variations, foothills, and peak interiors).
- Darkrai residual in Duskwood lake area (Nova competitive commentary on edge paths, surrounding purple forest, lake center, and full interior paths).
- Giratina residual within the purple vortex near Black Eclipse castle (outer field, inner ring, courtyard, throne room, and full castle interiors competitive Nova).

Gym rematches, Elite Four rematches, and Eclipse Arena (Journey-inspired competitive facility with Intensity scaling and companion following enabled). Additional post-game NPC trainers on islands (Tidefall, Mistral full interiors and docks), forests, marshes, mountains, and vortex with Gen 1-9 teams. More named specialized Aces on all landmarks including gym interiors, residual full sites, and remaining routes.

**v9.9 additions**: Expanded residual legendary dialogue stubs with map-specific competitive Nova interruptions on residual site full chambers and island interiors with precise dock angles; additional specialized Gen 1-9 Aces on remaining landmarks and islands; Journey QoL notes for companion following near all residual chambers, island interiors, deserts, mountains, forests, marshes, caves, and Eclipse Arena progressive teams with Gen 1-9.

All character sprites original. Pokémon sprites exclusively from pokesprite (Gen 7 overview) + PokéAPI bulk. Map fully adapted from provided official pixel map image — no FireRed geometry.
