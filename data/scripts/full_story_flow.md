# Full Story Flow — Pokémon Eclipse: Asterra (v9.2)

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

## Mid-game highlights (v9.2 expansion)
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
- **v9.2 additions**: Route 19 full coastal path to Harbor City with lighthouse and multi-building dock approaches; Emerald Grove southern ponds and small bridges refinements; Desert Ruins full multi-level interiors and surrounding dune patterns; Snowcrest Cave full multi-chamber depths; Frostpeak Mountains multi-peak snow density variations; Black Eclipse outer purple vortex field and forest approaches with gradient transitions; post-Champion residual expansions with more competitive Nova interruptions on exact landmark pixels; island settlement interiors expanded with building counts and dock angles; more specialized Gen 1-9 NPCs on remaining routes and residual sites.

## Additional competitive Nova races (v9.2)
[Previous sections from earlier versions retained as-is for continuity.]

- **New v9.2**: Route 19 full coastal approaches to Harbor City: Water/Flying competitive Nova with Gen 5-9 team along the docks and lighthouse; pure competition; Water and Flying Aces nearby matching coastal pixel clusters.
- **New v9.2**: Emerald Grove southern ponds with refined small bridges and path curvatures: Grass/Water competitive Nova with Gen 4-9 team around the ponds; specialized Grass and Water Aces locked to pond shapes.
- **New v9.2**: Desert Ruins multi-level temple interiors and full surrounding dune patterns: Rock/Psychic competitive Nova with Gen 6-9 team inside chambers and dune approaches; residual legendary foreshadow without support; Rock Aces matching temple pixel details.
- **New v9.2**: Black Eclipse outer purple vortex field transitions to inner ring: Dark/Ghost competitive Nova with Gen 8-9 team across the gradient; Umbra foreshadow, competitive only; Dark and Ghost Aces on vortex particle clusters.
- **New v9.2**: Tidefall Island and Mistral Isle full settlement interiors: Late-game competitive Nova with Gen 7-9 teams inside buildings and dock areas; island Aces with mixed Gen 1-9.
- **New v9.2**: Snowcrest Cave full multi-chamber ice formations and depths: Ice competitive Nova with residual legendary foreshadow; Ice Aces inside matching chamber details.
- **New v9.2**: Frostpeak Mountains multi-peak approaches and snow density variations: High-level Ice/Flying competitive Nova; Ice and Flying Aces on peak approaches.
- **New v9.2**: Post-game residual sites refined: Competitive Nova interruptions at Crystalwood lake depths (Celebi), Frostpeak peak summits (Rayquaza), Duskwood lake center (Darkrai), and Black Eclipse castle throne room (Giratina) with no support offered.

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

## Post-game (expanded v9.2)
Residual legendary encounters locked to landmarks:
- Celebi residual near Crystalwood Forest lake (time-based or post-Champion; Nova competitive commentary if encountered nearby on the perimeter paths or lake depths).
- Rayquaza residual above Frostpeak Mountains peaks (competitive Nova interruption on multi-peak approaches, summits, and snow density variations).
- Darkrai residual in Duskwood lake area (Nova competitive commentary on edge paths and lake center).
- Giratina residual within the purple vortex near Black Eclipse castle (inner ring and throne room competitive Nova).

Gym rematches, Elite Four rematches, and Eclipse Arena (Journey-inspired competitive facility with Intensity scaling and companion following enabled). Additional post-game NPC trainers on islands (Tidefall, Mistral full interiors), forests, marshes, mountains, and vortex with Gen 1-9 teams. More named specialized Aces on all landmarks including gym interiors and remaining routes.

**v9.2 additions**: Expanded residual legendary dialogue stubs with map-specific competitive Nova interruptions on Route 19 coastal, Emerald Grove ponds, Desert Ruins multi-level, Black Eclipse vortex gradients, Snowcrest Cave chambers, Frostpeak peaks, and island interiors; additional specialized Gen 1-9 Aces on remaining landmarks; Journey QoL notes for companion following near all residual sites, gym interiors, islands, deserts, mountains, forests, marshes, caves, and Eclipse Arena progressive teams with Gen 1-9.

All character sprites original. Pokémon sprites exclusively from pokesprite (Gen 7 overview) + PokéAPI bulk. Map fully adapted from provided official pixel map image — no FireRed geometry.
