# Full Story Flow — Pokémon Eclipse: Asterra (v11.6)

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

## Mid-game highlights (v11.6 expansion)
- **All 8 gym interiors**: Competitive Nova races inside gym buildings locked to exterior styles on the official pixel map.
- **Residual legendary site full chambers**: Ultra-precise expansions (Celestia temple inner tiers with exact stair counts and multi-level approaches, Frostpeak multi-peak summits with distinct shapes and snow pixel gradients, Duskwood lake center and full edge paths, Crystalwood large lake depths and northern perimeter, Desert Ruins lowest levels with multi-level temple interiors, Black Eclipse castle throne room + inner vortex layers and outer field gradient).
- **Island settlement interiors**: Tidefall and Mistral full docks with precise plank angles, building clusters, small hills, and settlement layouts.
- **Route edges refinements**: Remaining coastal, desert, forest, mountain, and marsh paths with path curvatures, bridge styles, boardwalk densities matching pixel map.
- **v11.6 additions**: Deeper residual legendary chamber interruptions with competitive Nova (exact stair counts on Celestia, snow pixel gradients on Frostpeak peaks, lake center depths on Duskwood/Crystalwood, lowest floor details on Desert Ruins, throne room + inner vortex layers on Black Eclipse); expanded Tidefall/Mistral island settlement interiors with precise dock plank angles and building clusters; additional specialized Gen 1-9 NPCs on residual full sites, island docks, and remaining route edges; refined Emerald Grove full pond network and Route 19 coastal path details.

## Additional competitive Nova races (v11.6)
[Previous sections from earlier versions retained as-is for continuity.]

- **New v11.6**: Celestia temple inner tiers — competitive Nova race with Psychic Gen 1-9 team, residual interruption on multi-level stairs.
- **New v11.6**: Frostpeak multi-peak summits — competitive Nova race with Flying/Dragon Gen 1-9 team, residual Rayquaza interruption on snow gradients.
- **New v11.6**: Duskwood lake center — competitive Nova race with Ghost/Dark Gen 1-9 team, residual Darkrai interruption.
- **New v11.6**: Crystalwood lake depths — competitive Nova race with Grass Gen 1-9 team, residual Celebi interruption on boardwalks and depths.
- **New v11.6**: Desert Ruins lowest levels — competitive Nova race with Ground/Rock Gen 1-9 team.
- **New v11.6**: Black Eclipse castle throne room + inner vortex — competitive Nova race with Dark Gen 1-9 team, residual Giratina interruption.
- **New v11.6**: Tidefall/Mistral island interiors — competitive Nova races with Water Gen 1-9 teams on precise dock angles.
- **New v11.6**: Remaining route edges (Routes 5-10, 14, coastal islets) — competitive Nova races with mixed Gen 1-9 teams locked to path curvatures.
- **New v11.6**: Emerald Grove full pond network — competitive Nova race with Grass/Water Gen 1-9 team on southern ponds and small bridges.
- **New v11.6**: Route 19 full coastal path — competitive Nova race with mixed Gen 1-9 team linking Twilight, Azure Marshes, and Harbor City.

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

## Post-game (expanded v11.6)
Residual legendary encounters locked to landmarks:
- Celebi residual near Crystalwood Forest lake (time-based or post-Champion; Nova competitive commentary if encountered nearby on the perimeter paths, boardwalks, lake depths, inner chambers, or southern/northern edges).
- Rayquaza residual above Frostpeak Mountains peaks (competitive Nova interruption on multi-peak approaches, summits, snow density variations, foothills, peak interiors, and coastal mountain edges).
- Darkrai residual in Duskwood lake area (Nova competitive commentary on edge paths, surrounding purple forest, lake center, full interior paths, and adjacent route edges).
- Giratina residual within the purple vortex near Black Eclipse castle (outer field, inner ring, courtyard, throne room, full castle interiors, and vortex edge approaches competitive Nova).

Gym rematches, Elite Four rematches, and Eclipse Arena (Journey-inspired competitive facility with Intensity scaling and companion following enabled). Additional post-game NPC trainers on islands (Tidefall, Mistral full interiors and docks), forests, marshes, mountains, desert edges, coastal paths, and vortex with Gen 1-9 teams. More named specialized Aces on all landmarks including gym interiors, residual full sites, remaining coastal/desert routes, northern mountain approaches, and island docks.

**v11.6 additions**: Expanded residual legendary dialogue stubs with map-specific competitive Nova interruptions on refined residual chambers (exact stair counts, snow pixel gradients, lake centers/depths, ruins lowest floors, castle throne room + inner vortex); expanded Tidefall/Mistral island settlement interiors with precise dock angles; additional specialized Gen 1-9 Aces on residual sites, islands, and remaining route edges; Journey QoL notes for companion following near all refined residual and island sites and Eclipse Arena progressive teams with Gen 1-9. Refined Emerald Grove pond network and Route 19 coastal path with competitive Nova races.

All character sprites original. Pokémon sprites exclusively from pokesprite (Gen 7 overview) + PokéAPI bulk. Map fully adapted from provided official pixel map image — no FireRed geometry.
