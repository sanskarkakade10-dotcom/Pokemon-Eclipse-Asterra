# Full Story Flow — Pokémon Eclipse: Asterra (v10.7)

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

## Mid-game highlights (v10.7 expansion)
- **Route 19 full coastal path**: Southeast marsh and coast road linking Twilight, Azure Marshes, and Harbor City with precise lighthouse, dock, and boardwalk details.
- **Emerald Grove pond network**: Southern green grove full pond, small bridges, dense tree coverage, and path curvatures matching the official pixel map.
- **Tidefall/Mistral island interiors**: Precise dock angles, building clusters, small hills, and settlement layouts.
- **Route 12 central river bridges**: Exact positions, wooden/stone plank styles, river conduit.
- **Black Eclipse outer-to-inner vortex**: Gradient transitions, castle courtyard, and multi-tower details.
- **Residual legendary site chambers**: Deeper expansions for Celestia temple inner tiers (stair counts), Frostpeak multi-peak summits (snow gradients), Duskwood lake center, Crystalwood lake depths, Desert Ruins lowest levels, and Black Eclipse castle throne room + inner vortex.
- **v10.5 additions**: Refined competitive Nova races on remaining landmark edges and interiors (Crystalwood northern lake perimeter, Duskwood full paths, Azure Marshes boardwalk network refinements, Desert Ruins multi-level full interiors, Glacier Pass ice bridges, Snowcrest Cave full chambers); more specialized Gen 1-9 NPCs; refined residual legendary interruptions with competitive Nova; Journey QoL deepening for following companions near all refined sites.
- **v10.6 additions**: Refined competitive Nova races on remaining coastal and desert route edges (Route 5 southern desert approach near Mirage Town/Desert Ruins, Route 6 Emerald Grove full approaches with pond edges, Route 7 southern coastal path with small islets, Route 8 Crystalwood southern highlands approach, Route 9 Azure Marshes edge boardwalks, Route 10 Crystalwood northern lake refinements); more specialized Gen 1-9 NPCs (Ground/Rock/Grass/Water/Fire Aces); refined residual legendary interruptions on site edges with competitive Nova; Journey QoL deepening for following companions near all refined coastal/desert sites.
- **v10.7 additions**: Refined competitive Nova races on northern mountain approaches (Route 15 Frostpeak foothills and Snowcrest Cave entrance, Glacier Pass full ice bridges and snow gradients, Iceveil Town snow-adjacent homes, Stormpeak City building clusters), deeper residual legendary site summits and chambers (Frostpeak multi-peak summits with distinct shapes and snow pixel gradients, Snowcrest Cave full multi-chamber ice formations), expanded island dock and settlement interiors (Tidefall southwest and Mistral southeast with precise plank angles and building counts), more specialized Gen 1-9 NPCs (Ice/Rock/Flying/Electric Aces on northern landmarks); refined residual legendary interruptions on mountain summits and island docks with competitive Nova; Journey QoL deepening for following companions near all refined northern and island sites.

## Additional competitive Nova races (v10.7)
[Previous sections from earlier versions retained as-is for continuity.]

- **New v10.7**: Route 15 northern foothill path between Frostpeak peaks, Snowcrest Cave entrance, and Stormpeak City — competitive Nova races with Ice/Rock teams matching snow density gradients and cave mouth details.
- **New v10.7**: Glacier Pass full interior ice bridges and snow gradients connecting Iceveil to Stormpeak — competitive Nova races with Ice/Flying teams locked to ice bridge styles and peak shapes.
- **New v10.7**: Iceveil Town snow-adjacent home clusters and Stormpeak City red/blue roof building layouts — competitive Nova races with Electric/Ice teams matching town exteriors on the official pixel map.
- **New v10.7**: Tidefall Island and Mistral Isle settlement interiors with exact dock plank angles and small building/hill counts — competitive Nova races with Water/Flying teams on island docks.
- **New v10.7**: Deeper residual legendary site summit and chamber interruptions with competitive Nova locked to official pixel map details (Frostpeak multi-peak summits, Snowcrest Cave ice chambers, island dock approaches).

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

## Post-game (expanded v10.7)
Residual legendary encounters locked to landmarks:
- Celebi residual near Crystalwood Forest lake (time-based or post-Champion; Nova competitive commentary if encountered nearby on the perimeter paths, boardwalks, lake depths, inner chambers, or southern/northern edges).
- Rayquaza residual above Frostpeak Mountains peaks (competitive Nova interruption on multi-peak approaches, summits, snow density variations, foothills, peak interiors, and coastal mountain edges).
- Darkrai residual in Duskwood lake area (Nova competitive commentary on edge paths, surrounding purple forest, lake center, full interior paths, and adjacent route edges).
- Giratina residual within the purple vortex near Black Eclipse castle (outer field, inner ring, courtyard, throne room, full castle interiors, and vortex edge approaches competitive Nova).

Gym rematches, Elite Four rematches, and Eclipse Arena (Journey-inspired competitive facility with Intensity scaling and companion following enabled). Additional post-game NPC trainers on islands (Tidefall, Mistral full interiors and docks), forests, marshes, mountains, desert edges, coastal paths, and vortex with Gen 1-9 teams. More named specialized Aces on all landmarks including gym interiors, residual full sites, remaining coastal/desert routes, northern mountain approaches, and island docks.

**v10.7 additions**: Expanded residual legendary dialogue stubs with map-specific competitive Nova interruptions on refined northern mountain summits, Snowcrest Cave chambers, and island dock approaches; additional specialized Gen 1-9 Aces on Route 15, Glacier Pass, Iceveil, Stormpeak, Tidefall, and Mistral; Journey QoL notes for companion following near all refined northern and island sites and Eclipse Arena progressive teams with Gen 1-9.

All character sprites original. Pokémon sprites exclusively from pokesprite (Gen 7 overview) + PokéAPI bulk. Map fully adapted from provided official pixel map image — no FireRed geometry.
