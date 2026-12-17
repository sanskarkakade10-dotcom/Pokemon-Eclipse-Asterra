# Full Story Flow — Pokémon Eclipse: Asterra (v10.0)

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

## Mid-game highlights (v10.0 expansion)
- **Route 19 full coastal path**: Marsh-to-coast transitions, lighthouse approaches near Twilight and Harbor; competitive Nova races with Water/Flying Gen 1-9 teams; specialized Aces along the path.
- **Emerald Grove complete pond and small-bridge network**: Path curvatures through dense trees and ponds; Grass/Bug competitive Nova; multiple specialized Aces with mixed Gen 1-9.
- **Additional residual post-Champion expansions**: Deeper chambers on residual sites with competitive Nova interruptions; island interiors further detailed.
- **Gym rematch stubs**: Locked to building exteriors matching the official pixel map; competitive Nova commentary on rematches.
- **v10.0 additions**: Refined competitive Nova races on Route 19 coastal path (marsh-to-coast transitions, lighthouse approaches), Emerald Grove complete pond and small-bridge network with path curvatures matching map, additional post-Champion residual legendary expansions (deeper chambers and island interiors), and gym rematch stubs; more specialized Gen 1-9 NPCs (Water, Grass, Flying, Ground Aces) on these sites and remaining edges; Journey QoL deepening for following companions near all residual chambers, island interiors, coastal paths, and grove ponds.

## Additional competitive Nova races (v10.0)
[Previous sections from earlier versions retained as-is for continuity.]

- **New v10.0**: Route 19 full coastal path — competitive Nova races with commentary at exact pixel landmarks: marsh-to-coast transitions, lighthouse approaches near Twilight Town and Harbor City. No support offered.
- **New v10.0**: Emerald Grove complete pond and small-bridge network — late competitive Nova races with Grass/Bug/Gen 1-9 teams matching pond densities, bridge styles, and path curvatures from the official map.
- **New v10.0**: Refined residual post-Champion expansions and gym rematch stubs with competitive Nova interruptions locked to official pixel map building exteriors and residual site chambers.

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

## Post-game (expanded v10.0)
Residual legendary encounters locked to landmarks:
- Celebi residual near Crystalwood Forest lake (time-based or post-Champion; Nova competitive commentary if encountered nearby on the perimeter paths, boardwalks, lake depths, or inner chambers).
- Rayquaza residual above Frostpeak Mountains peaks (competitive Nova interruption on multi-peak approaches, summits, snow density variations, foothills, and peak interiors).
- Darkrai residual in Duskwood lake area (Nova competitive commentary on edge paths, surrounding purple forest, lake center, and full interior paths).
- Giratina residual within the purple vortex near Black Eclipse castle (outer field, inner ring, courtyard, throne room, and full castle interiors competitive Nova).

Gym rematches, Elite Four rematches, and Eclipse Arena (Journey-inspired competitive facility with Intensity scaling and companion following enabled). Additional post-game NPC trainers on islands (Tidefall, Mistral full interiors and docks), forests, marshes, mountains, and vortex with Gen 1-9 teams. More named specialized Aces on all landmarks including gym interiors, residual full sites, and remaining routes.

**v10.0 additions**: Expanded residual legendary dialogue stubs with map-specific competitive Nova interruptions on Route 19 coastal paths and Emerald Grove pond networks; additional specialized Gen 1-9 Aces on remaining landmarks and islands; Journey QoL notes for companion following near all residual chambers, island interiors, coastal paths, grove ponds, deserts, mountains, forests, marshes, caves, and Eclipse Arena progressive teams with Gen 1-9.

All character sprites original. Pokémon sprites exclusively from pokesprite (Gen 7 overview) + PokéAPI bulk. Map fully adapted from provided official pixel map image — no FireRed geometry.
