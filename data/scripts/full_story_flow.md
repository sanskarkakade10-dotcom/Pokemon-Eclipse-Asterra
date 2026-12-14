# Full Story Flow — Pokémon Eclipse: Asterra (v7.3)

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

## Mid-game highlights (v7.3 expansion)
- **Crystalwood Forest lake**: Nova challenges player with Gen 3-6 team; NPC trainers with mixed Gen 1-9 (e.g., Bug Catcher, Ace Trainer).
- **Celestia Highlands temple stairs**: Solene (Psychic) foreshadow; competitive Nova race on multi-level stairs; Psychic NPCs.
- **Frostpeak Mountains / Snowcrest Cave / Glacier Pass**: Expanded Nova events and Ice-type NPCs; residual legendary foreshadow.
- **Black Eclipse Zone approach**: Purple vortex field and multi-towered castle visible; Umbra foreshadow; competitive Nova race refusing any alliance.
- **Additional route NPCs**: Named trainers on Routes 4, 7, 11, 14, 16, 18 with Gen 1-9 mixed teams (e.g., Bug Catcher on Route 11 near Seabreeze lighthouse, Psychic on Route 17 near Celestia, Rock-type on Route 4 desert edges, Flying on Route 14 islands).
- **Seabreeze City / Maren (Gym 2)**: Flying-type team; post-Gym Nova race near lighthouse docks.
- **Harbor City / Kael (Gym 4)**: Steel/Electric mix; competitive Nova near docks.
- **Iceveil Town / Frost (Gym 5)**: Ice-type; Nova race through Glacier Pass.
- **Stormpeak City / Vesper (Gym 6)**: Electric; Nova challenge near city center.
- **Twilight Town / Liora (Gym 7)**: Dark-type; Nova race near Duskwood edge.
- **Aurora City / Helios (Gym 8)**: Fire-type; Nova final pre-League race.

## Additional competitive Nova races (v7.3)
- Route 5 (near Tidefall Island dock): Nova challenges with Gen 2-4 team, comments on the island's isolation.
- Route 6 (Emerald Grove): Nova race near the southern pond; refuses help with the surrounding grass.
- Route 8/9 (near Azure Marshes): Competitive battle with mixed Gen 1-5; Nova notes the marsh's Eclipse resonance.
- Route 10/13 (Crystalwood edges): Nova with Gen 4-7 team near the large lake.
- Route 15 (near Snowcrest Cave): Ice-type competitive challenge.
- Route 17 (Celestia approach): Psychic-focused Nova race on the stairs.
- Route 19 (near Harbor / Black Eclipse approach): Final pre-League competitive Nova, refusing any alliance against Umbra.
- **v7.2**: Route 12 (central river bridge north of Eclipse Haven): Nova race with Gen 5-8 mixed team while crossing the multi-bridge river system; comments on the river's flow toward the central highlands.
- **v7.2**: Route 14 (west coast near Aurora City forests): Flying-focused competitive Nova near the coastal forests and small islands; refuses to share any notes on the surrounding wild encounters.
- **v7.2**: Sunspire Desert near Desert Ruins: Competitive Nova with Rock/Ground Gen 1-9 mix; notes the ruins' isolation without offering guidance.
- **New v7.3**: Route 3 (southeast near Harbor City docks and lighthouse): Competitive Nova with Water/Flying Gen 1-6 mix; comments on the lighthouse and docks without offering any travel tips.
- **New v7.3**: Route 7 (southern Emerald Grove coastal path): Nova race near the small southern islands and bridges; Gen 3-7 mixed team, refuses any shared strategy.
- **New v7.3**: Route 16 (near Black Eclipse Zone approach forests): Dark/Ghost competitive Nova with Gen 5-9 team; notes the purple vortex edge without alliance talk.
- **New v7.3**: Route 18 (east of Duskwood toward Twilight): Competitive Nova near the forest edge and small lake; Gen 4-8 mix, competitive only.
- **New v7.3**: Tidefall Island dock / Mistral Isle: Post-game or late-game island Nova challenges with Gen 1-9 teams, emphasizing isolation and competition.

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

## Post-game (expanded v7.3)
Residual legendary encounters locked to landmarks:
- Celebi residual near Crystalwood Forest lake (time-based or post-Champion; Nova competitive commentary if encountered nearby).
- Rayquaza residual above Frostpeak Mountains peaks.
- Darkrai residual in Duskwood lake area.
- Giratina residual within the purple vortex near Black Eclipse castle.

Gym rematches, Elite Four rematches, and Eclipse Arena (Journey-inspired competitive facility with Intensity scaling and companion following enabled). Additional post-game NPC trainers on islands (Tidefall, Mistral) with Gen 1-9 teams. More named Aces on remaining routes.

**v7.3 additions**: Expanded residual legendary dialogue stubs with map-specific competitive Nova interruptions on Routes 16/18 and island approaches; additional island post-game trainers near Mistral Isle dock (Flying Ace) and Tidefall settlement (Water Ace); Journey QoL notes for companion following near all residual sites and Eclipse Arena progressive teams with Gen 1-9.

All character sprites original. Pokémon sprites exclusively from pokesprite (Gen 7 overview) + PokéAPI bulk. Map fully adapted from provided official pixel map image — no FireRed geometry.
