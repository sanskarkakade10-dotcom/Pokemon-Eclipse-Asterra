# Full Story Flow — Pokémon Eclipse: Asterra (v10.5)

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

## Mid-game highlights (v10.5 expansion)
- **Route 19 full coastal path**: Southeast marsh and coast road linking Twilight, Azure Marshes, and Harbor City with precise lighthouse, dock, and boardwalk details.
- **Emerald Grove pond network**: Southern green grove full pond, small bridges, dense tree coverage, and path curvatures matching the official pixel map.
- **Tidefall/Mistral island interiors**: Precise dock angles, building clusters, small hills, and settlement layouts.
- **Route 12 central river bridges**: Exact positions, wooden/stone plank styles, river conduit.
- **Black Eclipse outer-to-inner vortex**: Gradient transitions, castle courtyard, and multi-tower details.
- **Residual legendary site chambers**: Deeper expansions for Celestia temple inner tiers (stair counts), Frostpeak multi-peak summits (snow gradients), Duskwood lake center, Crystalwood lake depths, Desert Ruins lowest levels, and Black Eclipse castle throne room + inner vortex.
- **v10.5 additions**: Refined competitive Nova races on remaining landmark edges and interiors (Crystalwood northern lake perimeter, Duskwood full paths, Azure Marshes boardwalk network refinements, Desert Ruins multi-level full interiors, Glacier Pass ice bridges, Snowcrest Cave full chambers); more specialized Gen 1-9 NPCs; refined residual legendary interruptions with competitive Nova; Journey QoL deepening for following companions near all refined sites.

## Additional competitive Nova races (v10.5)
[Previous sections from earlier versions retained as-is for continuity.]

- **New v10.5**: Crystalwood Forest northern lake perimeter and boardwalk densities — competitive Nova races with Grass/Water/Gen 1-9 teams matching large central lake and dense tree clusters.
- **New v10.5**: Duskwood full edge paths and lake center — competitive Nova races with Ghost/Dark teams locked to purple forest density and smaller eastern lake.
- **New v10.5**: Azure Marshes full boardwalk network and small bridges — competitive Nova races with Water/Poison teams matching wetland ponds and boardwalk densities.
- **New v10.5**: Desert Ruins multi-level full interiors and surrounding dune patterns — competitive Nova races with Ground/Rock teams at temple stairs and lowest floors.
- **New v10.5**: Glacier Pass ice bridges and snow gradients, Snowcrest Cave full multi-chamber depths — competitive Nova races with Ice/Rock teams.
- **New v10.5**: Deeper residual legendary site chambers with competitive Nova interruptions locked to official pixel map details (exact stair counts, snow pixel gradients, vortex particle layers, dock plank angles, lake centers/depths).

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

## Post-game (expanded v10.5)
Residual legendary encounters locked to landmarks:
- Celebi residual near Crystalwood Forest lake (time-based or post-Champion; Nova competitive commentary if encountered nearby on the perimeter paths, boardwalks, lake depths, or inner chambers).
- Rayquaza residual above Frostpeak Mountains peaks (competitive Nova interruption on multi-peak approaches, summits, snow density variations, foothills, and peak interiors).
- Darkrai residual in Duskwood lake area (Nova competitive commentary on edge paths, surrounding purple forest, lake center, and full interior paths).
- Giratina residual within the purple vortex near Black Eclipse castle (outer field, inner ring, courtyard, throne room, and full castle interiors competitive Nova).

Gym rematches, Elite Four rematches, and Eclipse Arena (Journey-inspired competitive facility with Intensity scaling and companion following enabled). Additional post-game NPC trainers on islands (Tidefall, Mistral full interiors and docks), forests, marshes, mountains, and vortex with Gen 1-9 teams. More named specialized Aces on all landmarks including gym interiors, residual full sites, and remaining routes.

**v10.5 additions**: Expanded residual legendary dialogue stubs with map-specific competitive Nova interruptions on refined landmark interiors and edges; additional specialized Gen 1-9 Aces on Crystalwood, Duskwood, Azure Marshes, Desert Ruins, Glacier Pass, Snowcrest Cave; Journey QoL notes for companion following near all refined sites and Eclipse Arena progressive teams with Gen 1-9.

All character sprites original. Pokémon sprites exclusively from pokesprite (Gen 7 overview) + PokéAPI bulk. Map fully adapted from provided official pixel map image — no FireRed geometry.
