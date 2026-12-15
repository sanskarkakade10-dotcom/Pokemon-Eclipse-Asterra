# Full Story Flow — Pokémon Eclipse: Asterra (v7.8)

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

## Mid-game highlights (v7.8 expansion)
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

## Additional competitive Nova races (v7.8)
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
- **v7.3**: Route 3 (southeast near Harbor City docks and lighthouse): Competitive Nova with Water/Flying Gen 1-6 mix; comments on the lighthouse and docks without offering any travel tips.
- **v7.3**: Route 7 (southern Emerald Grove coastal path): Nova race near the small southern islands and bridges; Gen 3-7 mixed team, refuses any shared strategy.
- **v7.3**: Route 16 (near Black Eclipse Zone approach forests): Dark/Ghost competitive Nova with Gen 5-9 team; notes the purple vortex edge without alliance talk.
- **v7.3**: Route 18 (east of Duskwood toward Twilight): Competitive Nova near the forest edge and small lake; Gen 4-8 mix, competitive only.
- **v7.3**: Tidefall Island dock / Mistral Isle: Post-game or late-game island Nova challenges with Gen 1-9 teams, emphasizing isolation and competition.
- **v7.4**: Route 9 (eastern Azure Marshes edge): Competitive Nova with Water/Grass Gen 2-6 mix near the boardwalks; comments on the marsh resonance without offering path advice.
- **v7.4**: Route 10 (northern Crystalwood Forest approach): Nova race with Gen 4-8 mixed team near the forest edge and lake visibility; refuses any shared encounter data.
- **v7.4**: Route 11 (Seabreeze west coast near lighthouse): Flying/Water competitive Nova with Gen 1-7 team; notes the lighthouse and coastal islets without travel tips.
- **v7.4**: Verdant Forest interior (central lake): Grass-focused Nova challenge with Gen 3-9 team; NPC Bug Catcher and Ace Trainer nearby with mixed Gen 1-9.
- **v7.4**: Azure Marshes boardwalks: Water Ace NPC and competitive Nova interruption with Gen 1-5 team, emphasizing competition over cooperation.
- **v7.5**: Route 2 (east of Eclipse Haven toward Azure Marshes): Competitive Nova with Water/Electric Gen 1-6 mix near the river fork and small bridges; comments on the central river flow without sharing any route data.
- **v7.5**: Route 4 (Sunspire Desert western approach near Mirage Town): Rock/Ground competitive Nova with Gen 2-7 team near the desert ruins edge; notes the isolation of Mirage Town without offering guidance.
- **v7.5**: Route 8 (near Crystalwood southern edges / central highlands approach): Mixed Gen 3-8 Nova race with Psychic/Grass focus; refuses any notes on the temple stairs visibility.
- **v7.5**: Route 13 (northern Crystalwood / Glacier Pass southern edge): Ice/Grass competitive Nova with Gen 4-9 team near the mountain base; comments on Frostpeak visibility without alliance talk.
- **v7.5**: Route 15 (Snowcrest Cave approach / Frostpeak foothills): Expanded Ice-type Nova challenge with Gen 5-9 team; residual legendary foreshadow near the cave entrance, competitive only.
- **v7.6**: Route 1 (central river bridges south of Eclipse Haven): Detailed competitive Nova race with Gen 1-4 mixed team while crossing the multiple bridges; comments on the river's path toward Aster Haven without any shared encounter tips or support.
- **v7.6**: Route 17 (Celestia Highlands multi-level temple stairs): Expanded Psychic-focused Nova with Gen 4-8 team ascending the stairs; notes the temple's Eclipse resonance without offering guidance on the highlands.
- **v7.6**: Tidefall Island interior / Mistral Isle settlement: Late-game competitive Nova challenges with Gen 6-9 teams near the docks and small settlements; emphasizes isolation and pure competition, no alliance against residual threats.
- **v7.6**: Black Eclipse Zone purple vortex edge forests (Route 16/19 approach): Dark/Ghost competitive Nova with Gen 7-9 team at the vortex gradient edge; comments on the castle towers and Umbra without any supportive talk.
- **v7.6**: Stormpeak City approach / Electric Ace NPC: Competitive Nova interruption with Electric Gen 3-7 mix near the city; Electric Ace trainer with Gen 1-9 team nearby.
- **v7.6**: Duskwood edge / Dark Ace NPC: Competitive Nova near the small lake with Dark Gen 4-8 team; Dark Ace NPC with mixed Gen 1-9, competitive only.
- **v7.7**: Route 5 detailed (Tidefall Island approach docks): Competitive Nova with Gen 2-5 Water/Ground mix near the island dock; comments on isolation without offering ferry or encounter tips.
- **v7.7**: Route 6 (Emerald Grove southern pond and coastal bridges): Expanded Nova race with Gen 3-7 Grass/Water team near the pond; refuses any shared strategy for the surrounding wild grass.
- **v7.7**: Route 7 (Emerald Grove southern coastal path and small islands): Competitive Nova with Gen 4-8 mixed team near the bridges and islets; notes the coastal isolation without support.
- **v7.7**: Route 9/10 (Azure Marshes boardwalks and Crystalwood northern edge): Nova with Gen 2-6 Water/Grass and Gen 4-8 mixed teams; competitive interruptions only.
- **v7.7**: Route 12 (central river multi-bridges north of Eclipse Haven): Expanded Nova race with Gen 5-9 mixed team while crossing; comments on river flow toward Celestia without guidance.
- **v7.7**: Route 13/15 (Crystalwood northern / Glacier Pass and Snowcrest Cave foothills): Ice/Grass and pure Ice competitive Nova challenges with Gen 4-9 teams; residual legendary foreshadow, competitive only.
- **v7.7**: Route 14/18 (west coast Aurora forests and east Duskwood edges): Flying and Dark competitive Nova near coastal forests and small lakes; Gen 3-8 teams, no alliance talk.
- **v7.7**: Route 19 (Harbor City docks / Black Eclipse approach): Final pre-League competitive Nova with Gen 6-9 mixed team near the lighthouse and vortex edge forests; refuses any joint plan against Umbra.
- **v7.7**: Desert Ruins (Sunspire Desert multi-level temple): Competitive Nova with Rock/Ground Gen 1-9 mix inside the ruins; notes the isolation and Eclipse resonance without offering exploration tips.
- **v7.7**: Glacier Pass interiors (Iceveil to Stormpeak path): Expanded Ice-type Nova race with Gen 5-9 team through the pass; competitive only, residual legendary foreshadow.
- **v7.7**: Island docks (Tidefall/Mistral expanded): Late-game competitive Nova with Gen 6-9 teams at settlements; pure competition, no residual threat alliance.
- **v7.7**: Purple vortex edge (Black Eclipse forests): Dark/Ghost competitive Nova with Gen 7-9 team at the gradient; comments on castle towers without support.
- **New v7.8**: Route 1 refined (central river multi-bridge crossings south of Eclipse Haven): Detailed competitive Nova race with Gen 1-5 mixed team while crossing specific wooden and stone bridges; comments on the river's path toward Aster Haven without any shared encounter tips or support.
- **New v7.8**: Route 2 refined (east of Eclipse Haven river fork): Competitive Nova with Water/Electric Gen 2-6 mix near the small bridges and fork; notes the central river flow without sharing route data.
- **New v7.8**: Route 3 refined (Harbor City southeast docks and lighthouse): Competitive Nova with Water/Flying Gen 1-7 mix near the lighthouse and docks; comments on the open sea view without offering travel tips.
- **New v7.8**: Route 4 refined (Sunspire Desert western near Desert Ruins): Rock/Ground competitive Nova with Gen 3-8 team near the multi-level temple edge; notes the isolation of Mirage Town without guidance.
- **New v7.8**: Route 8 refined (Crystalwood southern / highlands approach): Mixed Gen 4-9 Nova race with Psychic/Grass focus near the lake edge; refuses any notes on the temple stairs visibility.
- **New v7.8**: Route 11 refined (Seabreeze west coast near lighthouse): Flying/Water competitive Nova with Gen 2-8 team; notes the lighthouse and coastal islets without travel tips.
- **New v7.8**: Route 16 refined (Black Eclipse approach forests / vortex edge): Dark/Ghost competitive Nova with Gen 6-9 team at the gradient; comments on the castle towers without alliance talk.
- **New v7.8**: Route 17 refined (Celestia Highlands multi-tier temple stairs): Expanded Psychic-focused Nova with Gen 5-9 team ascending specific stair tiers; notes the temple's Eclipse resonance without offering guidance on the highlands.
- **New v7.8**: Tidefall Island / Mistral Isle interiors and docks: Late-game competitive Nova challenges with Gen 7-9 teams near settlements and docks; emphasizes isolation and pure competition, no residual threat alliance.
- **New v7.8**: Desert Ruins multi-level temple interiors: Competitive Nova with Rock/Ground Gen 2-9 mix inside the ruins levels; notes the isolation and Eclipse resonance without offering exploration tips.
- **New v7.8**: Black Eclipse castle approach and purple vortex inner ring: Dark/Ghost competitive Nova with Gen 8-9 team near the multi-towered castle; comments on Umbra without any supportive talk.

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

## Post-game (expanded v7.8)
Residual legendary encounters locked to landmarks:
- Celebi residual near Crystalwood Forest lake (time-based or post-Champion; Nova competitive commentary if encountered nearby).
- Rayquaza residual above Frostpeak Mountains peaks.
- Darkrai residual in Duskwood lake area.
- Giratina residual within the purple vortex near Black Eclipse castle.

Gym rematches, Elite Four rematches, and Eclipse Arena (Journey-inspired competitive facility with Intensity scaling and companion following enabled). Additional post-game NPC trainers on islands (Tidefall, Mistral) with Gen 1-9 teams. More named Aces on remaining routes.

**v7.8 additions**: Expanded residual legendary dialogue stubs with map-specific competitive Nova interruptions on refined Routes 1/2/3/4/8/11/16/17, islands interiors, Desert Ruins multi-level, and Black Eclipse castle approach; additional island, desert, mountain, and vortex post-game trainers (expanded Bug/Fairy/Ghost/Dragon Aces); Journey QoL notes for companion following near all residual sites, islands, deserts, mountains, and Eclipse Arena progressive teams with Gen 1-9.

All character sprites original. Pokémon sprites exclusively from pokesprite (Gen 7 overview) + PokéAPI bulk. Map fully adapted from provided official pixel map image — no FireRed geometry.
