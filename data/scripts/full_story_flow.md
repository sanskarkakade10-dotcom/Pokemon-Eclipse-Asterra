# Full Story Flow — Pokémon Eclipse: Asterra (v11.0)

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

## Mid-game highlights (v11.0 expansion)
- **All 8 gym interiors**: Competitive Nova races inside gym buildings locked to exterior styles on the official pixel map (Aurelia blue civic, Maren lighthouse-adjacent, Solene temple, Kael industrial docks, Frost snow homes, Vesper red/blue roofs, Liora purple roofs + lighthouse, Helios warm roofs).
- **Residual legendary site full chambers**: Ultra-precise expansions (Celestia temple inner tiers with exact stair counts and multi-level approaches, Frostpeak multi-peak summits with distinct shapes and snow pixel gradients, Duskwood lake center and full edge paths, Crystalwood large lake depths and northern perimeter, Desert Ruins lowest levels with multi-level temple interiors, Black Eclipse castle throne room + inner vortex layers and outer field gradient).
- **Island settlement interiors**: Tidefall and Mistral full docks with precise plank angles, building clusters, small hills, and settlement layouts.
- **Route edges refinements**: Remaining coastal, desert, forest, mountain, and marsh paths with path curvatures, bridge styles, boardwalk densities matching pixel map.
- **Additional route expansions (v11.0)**: Refined competitive Nova races on Routes 5 (southern coastal desert edge near Mirage Town), 6 (Emerald Grove full approaches and pond network), 7 (southern coastal path with islets), 12 (central river bridges with plank styles), 13 (northern Crystalwood / Glacier Pass edge), 15 (Snowcrest Cave / Frostpeak foothills), 16 (Black Eclipse approach forests and vortex edge), 17 (Celestia temple multi-level approaches), 18 (east of Duskwood full paths), and 19 (full coastal path Twilight to Azure to Harbor).
- **v10.7–v10.9 retained**: Northern mountain approaches, residual summits, island docks, gym interiors, Journey QoL deepening.
- **v11.0 additions**: Expanded Gen-1 encounter tables in overlay for Routes 5–7/12–13/15–19; more specialized Gen 1-9 NPCs locked to these route landmarks; refined residual legendary interruptions with competitive Nova at exact landmark details on these routes; Journey QoL deepening for following companions near all refined route edges.

## Additional competitive Nova races (v11.0)
[Previous sections from earlier versions retained as-is for continuity.]

- **New v11.0**: Route 5 southern coastal desert edge near Mirage Town / Desert Ruins — competitive Nova race with Ground/Rock Gen 1-9 team, dune patterns and oasis approaches.
- **New v11.0**: Route 6 Emerald Grove full approaches and southern pond network — competitive Nova race with Grass Gen 1-9 team, small bridges and path curvatures.
- **New v11.0**: Route 7 southern coastal path with islets — competitive Nova race with Water/Flying Gen 1-9 team.
- **New v11.0**: Route 12 central river bridges (wooden/stone plank styles, river conduit) — competitive Nova race with mixed Gen 1-9 team.
- **New v11.0**: Route 13 northern Crystalwood / Glacier Pass edge — competitive Nova race with Ice/Rock Gen 1-9 team.
- **New v11.0**: Route 15 Snowcrest Cave / Frostpeak foothills — competitive Nova race with Ice/Flying Gen 1-9 team, snow gradients.
- **New v11.0**: Route 16 Black Eclipse approach forests and vortex edge — competitive Nova race with Dark/Ghost Gen 1-9 team, outer-to-inner gradient.
- **New v11.0**: Route 17 Celestia temple multi-level approaches and stair counts — competitive Nova race with Psychic Gen 1-9 team.
- **New v11.0**: Route 18 east of Duskwood full paths — competitive Nova race with Ghost/Dark Gen 1-9 team.
- **New v11.0**: Route 19 full coastal path (Twilight to Azure Marshes to Harbor City with lighthouse/dock/boardwalk details) — competitive Nova race with Water/Electric Gen 1-9 team.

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

## Post-game (expanded v11.0)
Residual legendary encounters locked to landmarks:
- Celebi residual near Crystalwood Forest lake (time-based or post-Champion; Nova competitive commentary if encountered nearby on the perimeter paths, boardwalks, lake depths, inner chambers, or southern/northern edges).
- Rayquaza residual above Frostpeak Mountains peaks (competitive Nova interruption on multi-peak approaches, summits, snow density variations, foothills, peak interiors, and coastal mountain edges).
- Darkrai residual in Duskwood lake area (Nova competitive commentary on edge paths, surrounding purple forest, lake center, full interior paths, and adjacent route edges).
- Giratina residual within the purple vortex near Black Eclipse castle (outer field, inner ring, courtyard, throne room, full castle interiors, and vortex edge approaches competitive Nova).

Gym rematches, Elite Four rematches, and Eclipse Arena (Journey-inspired competitive facility with Intensity scaling and companion following enabled). Additional post-game NPC trainers on islands (Tidefall, Mistral full interiors and docks), forests, marshes, mountains, desert edges, coastal paths, and vortex with Gen 1-9 teams. More named specialized Aces on all landmarks including gym interiors, residual full sites, remaining coastal/desert routes, northern mountain approaches, and island docks.

**v11.0 additions**: Expanded residual legendary dialogue stubs with map-specific competitive Nova interruptions on refined route edges (Routes 5-7/12-13/15-19); additional specialized Gen 1-9 Aces on these routes; Journey QoL notes for companion following near all refined route edges and Eclipse Arena progressive teams with Gen 1-9.

All character sprites original. Pokémon sprites exclusively from pokesprite (Gen 7 overview) + PokéAPI bulk. Map fully adapted from provided official pixel map image — no FireRed geometry.
