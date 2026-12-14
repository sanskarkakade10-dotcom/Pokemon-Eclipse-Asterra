# Full Story Flow — Pokémon Eclipse: Asterra (v6.9)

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
Detailed stubs continue with competitive Nova race on Route 1 bridge, wild encounters, and Gym 1 battle.

## Mid-game highlights (v6.9 expansion)
- **Crystalwood Forest lake**: Nova challenges player with Gen 3-6 team; NPC trainers with mixed Gen 1-9.
- **Celestia Highlands temple stairs**: Solene (Psychic) foreshadow; competitive Nova race on multi-level stairs.
- **Frostpeak Mountains / Snowcrest Cave / Glacier Pass**: Expanded Nova events and Ice-type NPCs; residual legendary foreshadow (e.g., Articuno-like or original Eclipse residual).
- **Black Eclipse Zone approach**: Purple vortex field and multi-towered castle visible; Umbra foreshadow; competitive Nova race refusing any alliance.
- **Additional route NPCs**: Named trainers on Routes 4, 7, 11, 14, 16, 18 with Gen 1-9 mixed teams (e.g., Bug Catcher on Route 11 near Seabreeze lighthouse, Psychic on Route 17 near Celestia).

## Endgame — Black Eclipse Zone & Umbra
```
BlackEclipse_EventScript_UmbraApproach::
	msgbox BlackEclipse_Text_UmbraCompetitive, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_UMBRA, BlackEclipse_Text_UmbraPre, BlackEclipse_Text_UmbraPost
	msgbox BlackEclipse_Text_EclipseCycleEnds, MSGBOX_DEFAULT
	setflag FLAG_UMBRA_DEFEATED
	end
```

## Post-game (expanded v6.9)
Residual legendary encounters locked to landmarks:
- Celebi residual near Crystalwood Forest lake (time-based or post-Champion).
- Rayquaza residual above Frostpeak Mountains peaks.
- Darkrai residual in Duskwood lake area.
- Giratina residual within the purple vortex near Black Eclipse castle.

Gym rematches, Elite Four rematches, and Eclipse Arena (Journey-inspired competitive facility with Intensity scaling and companion following enabled).

All character sprites original. Pokémon sprites exclusively from pokesprite (Gen 7 overview) + PokéAPI bulk. Map fully adapted from provided official pixel map image — no FireRed geometry.
