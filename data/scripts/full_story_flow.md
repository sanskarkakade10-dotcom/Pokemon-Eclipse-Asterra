# Full Story Flow — Pokémon Eclipse: Asterra (v9.5)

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

## Mid-game highlights (v9.5 expansion)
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
- **v9.5 additions**: Deeper competitive Nova races inside all 8 gym interiors (locked to building exteriors and interior layouts matching pixel map) and full residual legendary site interiors (Celestia temple inner chambers, Frostpeak peak summits and snow fields, Duskwood lake center, Crystalwood lake depths, Desert Ruins lowest level, Black Eclipse castle throne room and inner vortex); more specialized Gen 1-9 NPCs on remaining route edges and small coastal islets; Journey QoL deepening for following companions near all residual, gym interiors, and island sites.

## Additional competitive Nova races (v9.5)
[Previous sections from earlier versions retained as-is for continuity.]

- **New v9.5**: All 8 Gym full interior paths — competitive Nova races post-approach but pre-badge with Gen 1-9 teams matching the Gym Leader's type theme but strictly competitive (no support, no healing, no items shared). Locked to interior spaces visible from building exteriors on the official pixel map.
- **New v9.5**: Residual legendary site full interiors — competitive Nova interruptions with commentary at exact pixel landmarks: Celestia temple inner chambers and multi-tier interiors, Frostpeak multi-peak snow density variations and summits, Duskwood lake center and surrounding purple forest paths, Crystalwood lake depths and perimeter, Desert Ruins lowest multi-level floors, Black Eclipse castle throne room and inner vortex. No support offered.
- **New v9.5**: Small coastal islets near Route 7 and Route 3 fully expanded interiors — late competitive Nova races with Water/Flying Gen 1-9 teams; matching islet pixel clusters and dock angles.
- **New v9.5**: Path curvatures through Verdant Forest, Crystalwood, Emerald Grove, and Azure Marshes — refined Grass/Water competitive Nova with Gen 4-9 teams along exact boardwalk, lake perimeter, and pond network paths.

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

## Post-game (expanded v9.5)
Residual legendary encounters locked to landmarks:
- Celebi residual near Crystalwood Forest lake (time-based or post-Champion; Nova competitive commentary if encountered nearby on the perimeter paths, boardwalks, lake depths, or inner chambers).
- Rayquaza residual above Frostpeak Mountains peaks (competitive Nova interruption on multi-peak approaches, summits, snow density variations, foothills, and peak interiors).
- Darkrai residual in Duskwood lake area (Nova competitive commentary on edge paths, surrounding purple forest, lake center, and full interior paths).
- Giratina residual within the purple vortex near Black Eclipse castle (outer field, inner ring, courtyard, throne room, and full castle interiors competitive Nova).

Gym rematches, Elite Four rematches, and Eclipse Arena (Journey-inspired competitive facility with Intensity scaling and companion following enabled). Additional post-game NPC trainers on islands (Tidefall, Mistral full interiors and docks), forests, marshes, mountains, and vortex with Gen 1-9 teams. More named specialized Aces on all landmarks including gym interiors, residual full sites, and remaining routes.

**v9.5 additions**: Expanded residual legendary dialogue stubs with map-specific competitive Nova interruptions on gym interiors and residual site full interiors; additional specialized Gen 1-9 Aces on remaining landmarks, small islets, and route edges; Journey QoL notes for companion following near all residual sites, gym interiors, islands, deserts, mountains, forests, marshes, caves, and Eclipse Arena progressive teams with Gen 1-9.

All character sprites original. Pokémon sprites exclusively from pokesprite (Gen 7 overview) + PokéAPI bulk. Map fully adapted from provided official pixel map image — no FireRed geometry.
