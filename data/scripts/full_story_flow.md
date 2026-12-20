# Full Story Flow — Pokémon Eclipse: Asterra (v12.7)

Consolidated pret-style script stubs for the original Eclipse Cycle. All events locked to official Asterra Region pixel map landmarks. Rival Nova is strictly competitive and non-supportive. Pokémon from Gen 1-9. Eclipse Mega / Dynamax / Z-Moves available as regional systems. Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world style navigation aids) adapted from journey-v1.0.3.gba.

**ROM note (v11.9+):** The built GBA applies Asterra **town/city** display names and Gen-1 early wild tables. Dungeon/landmark display names that are hard-coded in pret `region_map.c` stay stock for link safety; full landmark names remain design-complete in `data/maps/asterra_map_headers.json`.

## Opening — Aster Haven
```
AsterHaven_EventScript_LyraIntro::
	lock
	faceplayer
	msgbox AsterHaven_Text_LyraWelcome, MSGBOX_DEFAULT
	msgbox AsterHaven_Text_EclipseCycleBegins, MSGBOX_DEFAULT
	call Asterra_StarterGenerationMenu
	msgbox AsterHaven_Text_ChooseYourPath, MSGBOX_DEFAULT
	setflag FLAG_SYS_POKEMON_GET
	closemessage
	release
	end

AsterHaven_EventScript_NovaChallenge::
	lockall
	msgbox AsterHaven_Text_NovaCompetitive, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_NOVA_1, AsterHaven_Text_NovaPre, AsterHaven_Text_NovaPost
	msgbox AsterHaven_Text_NovaLeaves, MSGBOX_DEFAULT
	setflag FLAG_NOVA_1_DEFEATED
	releaseall
	end

AsterHaven_Text_LyraWelcome:
	.string "Welcome to ASTER HAVEN.\n"
	.string "I am Professor LYRA.\p"
	.string "The Eclipse Cycle has begun.\n"
	.string "Choose carefully—your path shapes\n"
	.string "the resonance of this region.$"

AsterHaven_Text_NovaCompetitive:
	.string "NOVA: Don't expect me to hold back.\n"
	.string "I pick the starter that beats yours.\p"
	.string "Win or lose, I leave. No help.\n"
	.string "Prove you belong on this path.$"
```

## Route 1 → Eclipse Haven (Gym 1 / Aurelia)
```
Route1_EventScript_NovaRaceBridge::
	lockall
	msgbox Route1_Text_NovaRace, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_NOVA_2, Route1_Text_NovaPre, Route1_Text_NovaPost
	msgbox Route1_Text_NovaLeavesAgain, MSGBOX_DEFAULT
	setflag FLAG_NOVA_2_DEFEATED
	releaseall
	end

EclipseHaven_Gym_EventScript_Aurelia::
	lock
	faceplayer
	msgbox EclipseHaven_Text_AureliaChallenge, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_LEADER_AURELIA, EclipseHaven_Text_AureliaPre, EclipseHaven_Text_AureliaPost
	msgbox EclipseHaven_Text_BadgeReceived, MSGBOX_DEFAULT
	setflag FLAG_BADGE01_GET
	setflag FLAG_DEFEATED_AURELIA
	release
	end
```
Detailed competitive Nova race on Route 1 bridge; wild encounters Gen 1 mix (Oddish, Bellsprout, Pidgey, Rattata, Spearow); Gym 1 battle with Water-type team (Aurelia).

## Seabreeze City → Gym 2 / Maren (Flying)
```
Seabreeze_EventScript_NovaRaceLighthouse::
	lockall
	msgbox Seabreeze_Text_NovaCompetitive, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_NOVA_3, Seabreeze_Text_NovaPre, Seabreeze_Text_NovaPost
	msgbox Seabreeze_Text_NovaLeavesNoHelp, MSGBOX_DEFAULT
	setflag FLAG_NOVA_3_DEFEATED
	releaseall
	end

Seabreeze_Gym_EventScript_Maren::
	lock
	faceplayer
	msgbox Seabreeze_Text_MarenChallenge, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_LEADER_MAREN, Seabreeze_Text_MarenPre, Seabreeze_Text_MarenPost
	msgbox Seabreeze_Text_BadgeReceived, MSGBOX_DEFAULT
	setflag FLAG_BADGE02_GET
	setflag FLAG_DEFEATED_MAREN
	release
	end
```
Competitive Nova race near the Seabreeze lighthouse and coastal building approaches. Gym 2 with Flying-type team (Maren). Wilds and trainers locked to coastal pixel-map details.

## Route 12 → Celestia Highlands (Gym 3 / Solene)
```
Route12_EventScript_NovaRaceBridges::
	lockall
	msgbox Route12_Text_NovaCompetitiveBridges, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_NOVA_4, Route12_Text_NovaPre, Route12_Text_NovaPost
	msgbox Route12_Text_NovaLeavesNoHelp, MSGBOX_DEFAULT
	setflag FLAG_NOVA_4_DEFEATED
	releaseall
	end

CelestiaHighlands_Gym_EventScript_Solene::
	lock
	faceplayer
	msgbox Celestia_Text_SoleneChallenge, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_LEADER_SOLENE, Celestia_Text_SolenePre, Celestia_Text_SolenePost
	msgbox Celestia_Text_BadgeReceived, MSGBOX_DEFAULT
	setflag FLAG_BADGE03_GET
	setflag FLAG_DEFEATED_SOLENE
	release
	end

Route12_Text_NovaCompetitiveBridges:
	.string "NOVA: The bridges and stairs ahead\n"
	.string "won't wait. I train harder than you.\p"
	.string "Beat me or fall behind. No guidance\n"
	.string "from me—only competition.$"

Celestia_Text_SoleneChallenge:
	.string "SOLENE: The temple stairs resonate\n"
	.string "with the Eclipse Cycle. Show me your\p"
	.string "focus. My Psychic team draws from\n"
	.string "Generations 1 through 9.$"
```
Competitive Nova race on Route 12 central river bridges and highland approach stairs leading to the multi-tier Celestia temple. Gym 3 with Psychic-type team (Solene). Wilds and trainers locked to highland tree density and temple exterior on the official pixel map.

## Harbor City → Gym 4 / Kael (Steel)
```
Harbor_EventScript_NovaRaceDocks::
	lockall
	msgbox Harbor_Text_NovaCompetitiveDocks, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_NOVA_5, Harbor_Text_NovaPre, Harbor_Text_NovaPost
	msgbox Harbor_Text_NovaLeavesNoHelp, MSGBOX_DEFAULT
	setflag FLAG_NOVA_5_DEFEATED
	releaseall
	end

Harbor_Gym_EventScript_Kael::
	lock
	faceplayer
	msgbox Harbor_Text_KaelChallenge, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_LEADER_KAEL, Harbor_Text_KaelPre, Harbor_Text_KaelPost
	msgbox Harbor_Text_BadgeReceived, MSGBOX_DEFAULT
	setflag FLAG_BADGE04_GET
	setflag FLAG_DEFEATED_KAEL
	release
	end

Harbor_Text_NovaCompetitiveDocks:
	.string "NOVA: The docks and industrial paths\n"
	.string "don't care about your progress.\p"
	.string "I train harder. Beat me or stay\n"
	.string "behind. No help from me.$"

Harbor_Text_KaelChallenge:
	.string "KAEL: Steel endures the Eclipse.\n"
	.string "My team mixes Generations 1-9.\p"
	.string "Show me your resolve on these\n"
	.string "docks and industrial grounds.$"
```
Competitive Nova race on Harbor City multi-building docks, industrial layouts, and lighthouse approaches (Route 3 / Route 19 edges). Gym 4 with Steel-type team (Kael). Wilds and trainers locked to dock plank styles and building clusters on the official pixel map.

## Iceveil Town → Gym 5 / Frost (Ice)
```
Iceveil_EventScript_NovaRaceSnowHomes::
	lockall
	msgbox Iceveil_Text_NovaCompetitiveSnow, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_NOVA_6, Iceveil_Text_NovaPre, Iceveil_Text_NovaPost
	msgbox Iceveil_Text_NovaLeavesNoHelp, MSGBOX_DEFAULT
	setflag FLAG_NOVA_6_DEFEATED
	releaseall
	end

Iceveil_Gym_EventScript_Frost::
	lock
	faceplayer
	msgbox Iceveil_Text_FrostChallenge, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_LEADER_FROST, Iceveil_Text_FrostPre, Iceveil_Text_FrostPost
	msgbox Iceveil_Text_BadgeReceived, MSGBOX_DEFAULT
	setflag FLAG_BADGE05_GET
	setflag FLAG_DEFEATED_FROST
	release
	end

Iceveil_Text_NovaCompetitiveSnow:
	.string "NOVA: The snow and foothills\n"
	.string "won't slow me. I train harder.\p"
	.string "Beat me here or stay cold behind.\n"
	.string "No help—only competition.$"

Iceveil_Text_FrostChallenge:
	.string "FROST: Ice endures the Eclipse Cycle.\n"
	.string "My team mixes Generations 1-9.\p"
	.string "Show me your resolve among the\n"
	.string "snow-adjacent homes and peaks.$"
```
Competitive Nova race near Iceveil Town snow-adjacent homes and Frostpeak foothills approaches (Route 15 / Glacier Pass edges). Gym 5 with Ice-type team (Frost). Wilds and trainers locked to snow density, peak shapes, and home clusters on the official pixel map.

## Stormpeak City → Gym 6 / Vesper (Electric)
```
Stormpeak_EventScript_NovaRaceMountainClusters::
	lockall
	msgbox Stormpeak_Text_NovaCompetitiveClusters, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_NOVA_7, Stormpeak_Text_NovaPre, Stormpeak_Text_NovaPost
	msgbox Stormpeak_Text_NovaLeavesNoHelp, MSGBOX_DEFAULT
	setflag FLAG_NOVA_7_DEFEATED
	releaseall
	end

Stormpeak_Gym_EventScript_Vesper::
	lock
	faceplayer
	msgbox Stormpeak_Text_VesperChallenge, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_LEADER_VESPER, Stormpeak_Text_VesperPre, Stormpeak_Text_VesperPost
	msgbox Stormpeak_Text_BadgeReceived, MSGBOX_DEFAULT
	setflag FLAG_BADGE06_GET
	setflag FLAG_DEFEATED_VESPER
	release
	end

Stormpeak_Text_NovaCompetitiveClusters:
	.string "NOVA: The mountain city clusters\n"
	.string "and high paths won't hold me back.\p"
	.string "I train harder. Beat me or fall\n"
	.string "behind. No support from me.$"

Stormpeak_Text_VesperChallenge:
	.string "VESPER: Electricity surges with the\n"
	.string "Eclipse Cycle. My team mixes Gen 1-9.\p"
	.string "Prove your power among these\n"
	.string "mountain building clusters.$"
```
Competitive Nova race among Stormpeak City mountain building clusters and high approaches (near Route 13 / Route 15 edges). Gym 6 with Electric-type team (Vesper). Wilds and trainers locked to city cluster layouts and mountain pixel-map details.

## Twilight Town → Gym 7 / Liora (Dark)
```
Twilight_EventScript_NovaRaceDuskBuildings::
	lockall
	msgbox Twilight_Text_NovaCompetitiveDusk, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_NOVA_8, Twilight_Text_NovaPre, Twilight_Text_NovaPost
	msgbox Twilight_Text_NovaLeavesNoHelp, MSGBOX_DEFAULT
	setflag FLAG_NOVA_8_DEFEATED
	releaseall
	end

Twilight_Gym_EventScript_Liora::
	lock
	faceplayer
	msgbox Twilight_Text_LioraChallenge, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_LEADER_LIORA, Twilight_Text_LioraPre, Twilight_Text_LioraPost
	msgbox Twilight_Text_BadgeReceived, MSGBOX_DEFAULT
	setflag FLAG_BADGE07_GET
	setflag FLAG_DEFEATED_LIORA
	release
	end

Twilight_Text_NovaCompetitiveDusk:
	.string "NOVA: The dusk palette and lighthouse\n"
	.string "won't dim my training. I push harder.\p"
	.string "Beat me here or stay in the shadows.\n"
	.string "No help from me—only rivalry.$"

Twilight_Text_LioraChallenge:
	.string "LIORA: Darkness deepens with the\n"
	.string "Eclipse Cycle. My team mixes Gen 1-9.\p"
	.string "Prove your light among these\n"
	.string "dusk-palette buildings and paths.$"
```
Competitive Nova race among Twilight Town dusk-palette building orientations, lighthouse approaches, and Route 18/19 edges. Gym 7 with Dark-type team (Liora). Wilds and trainers locked to building roof colors, tree densities, and lighthouse placement on the official pixel map.

## Aurora City → Gym 8 / Helios (Fire)
```
Aurora_EventScript_NovaRaceWarmRoofs::
	lockall
	msgbox Aurora_Text_NovaCompetitiveWarm, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_NOVA_9, Aurora_Text_NovaPre, Aurora_Text_NovaPost
	msgbox Aurora_Text_NovaLeavesNoHelp, MSGBOX_DEFAULT
	setflag FLAG_NOVA_9_DEFEATED
	releaseall
	end

Aurora_Gym_EventScript_Helios::
	lock
	faceplayer
	msgbox Aurora_Text_HeliosChallenge, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_LEADER_HELIOS, Aurora_Text_HeliosPre, Aurora_Text_HeliosPost
	msgbox Aurora_Text_BadgeReceived, MSGBOX_DEFAULT
	setflag FLAG_BADGE08_GET
	setflag FLAG_DEFEATED_HELIOS
	release
	end

Aurora_Text_NovaCompetitiveWarm:
	.string "NOVA: The forest-adjacent warm roofs\n"
	.string "and paths won't slow me. I train more.\p"
	.string "Beat me or remain behind. No support,\n"
	.string "only pure competition.$"

Aurora_Text_HeliosChallenge:
	.string "HELIOS: Fire burns brighter with the\n"
	.string "Eclipse Cycle. My team mixes Gen 1-9.\p"
	.string "Show your resolve among these\n"
	.string "warm roof clusters and forest edges.$"
```
Competitive Nova race on Aurora City forest-adjacent warm roof paths and Route 14 approaches. Gym 8 with Fire-type team (Helios). Wilds and trainers locked to building styles, roof color clusters, and forest density on the official pixel map.

Each gym has interior competitive Nova race stubs locked to building exteriors on the official pixel map.

## Endgame — Elite Four & Champion Nova
```
EliteFour_EventScript_Resonance::
	lockall
	msgbox EliteFour_Text_ResonanceTheme, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_E4_RESONANCE, EliteFour_Text_ResonancePre, EliteFour_Text_ResonancePost
	msgbox EliteFour_Text_ResonanceLeaves, MSGBOX_DEFAULT
	setflag FLAG_E4_1_DEFEATED
	releaseall
	end

EliteFour_EventScript_Amplification::
	lockall
	msgbox EliteFour_Text_AmplificationTheme, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_E4_AMPLIFICATION, EliteFour_Text_AmplificationPre, EliteFour_Text_AmplificationPost
	msgbox EliteFour_Text_AmplificationLeaves, MSGBOX_DEFAULT
	setflag FLAG_E4_2_DEFEATED
	releaseall
	end

EliteFour_EventScript_Catalyst::
	lockall
	msgbox EliteFour_Text_CatalystTheme, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_E4_CATALYST, EliteFour_Text_CatalystPre, EliteFour_Text_CatalystPost
	msgbox EliteFour_Text_CatalystLeaves, MSGBOX_DEFAULT
	setflag FLAG_E4_3_DEFEATED
	releaseall
	end

EliteFour_EventScript_EclipseCore::
	lockall
	msgbox EliteFour_Text_EclipseCoreTheme, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_E4_ECLIPSE_CORE, EliteFour_Text_EclipseCorePre, EliteFour_Text_EclipseCorePost
	msgbox EliteFour_Text_EclipseCoreLeaves, MSGBOX_DEFAULT
	setflag FLAG_E4_4_DEFEATED
	releaseall
	end

Champion_EventScript_NovaFinal::
	lockall
	msgbox Champion_Text_NovaCompetitiveFinal, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_NOVA_CHAMPION, Champion_Text_NovaPre, Champion_Text_NovaPost
	msgbox Champion_Text_NovaLeavesNoSupport, MSGBOX_DEFAULT
	setflag FLAG_NOVA_CHAMPION_DEFEATED
	releaseall
	end

EliteFour_Text_ResonanceTheme:
	.string "The Resonance of the Eclipse Cycle\n"
	.string "tests Mega bonds. No mercy here.$"

EliteFour_Text_AmplificationTheme:
	.string "Amplification surges Dynamax power.\n"
	.string "Prove your scale against mine.$"

EliteFour_Text_CatalystTheme:
	.string "Catalysts unlock Z-Moves.\n"
	.string "Only the focused endure.$"

EliteFour_Text_EclipseCoreTheme:
	.string "The Eclipse Core binds all systems.\n"
	.string "Face the full cycle or fall.$"

Champion_Text_NovaCompetitiveFinal:
	.string "NOVA: You reached the end.\n"
	.string "I still won't support you.\p"
	.string "Beat the Champion or the Cycle\n"
	.string "ends without you. Pure rivalry.$"
```
Competitive Nova as Champion. Elite Four themes locked to Eclipse Resonance (Mega), Amplification (Dynamax/Gigantamax), Catalysts (Z-Moves), and Eclipse Core. Teams mix Gen 1-9. Events locked to Black Eclipse Zone castle approach and League structure on the official pixel map.

## Black Eclipse Zone & Umbra
```
BlackEclipse_EventScript_UmbraApproach::
	lockall
	msgbox BlackEclipse_Text_UmbraCompetitive, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_UMBRA, BlackEclipse_Text_UmbraPre, BlackEclipse_Text_UmbraPost
	msgbox BlackEclipse_Text_EclipseCycleEnds, MSGBOX_DEFAULT
	setflag FLAG_UMBRA_DEFEATED
	releaseall
	end

BlackEclipse_Text_UmbraCompetitive:
	.string "UMBRA: The purple vortex and castle\n"
	.string "are mine. Nova races ahead still.\p"
	.string "No alliance. Face the Cycle's end\n"
	.string "alone or not at all.$"
```
Competitive approach through outer vortex field to inner castle courtyard and throne room. Nova interrupts residual sites with competitive commentary. Umbra confrontation locked to purple gradient and castle details on the official pixel map.

## Post-game residual legendary interruptions
```
Residual_EventScript_CelebiNovaInterrupt::
	lockall
	msgbox Residual_Text_NovaCelebi, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_NOVA_POST_CELEBI, Residual_Text_NovaPre, Residual_Text_NovaPost
	setflag FLAG_NOVA_CELEBI_INTERRUPT
	releaseall
	end

Residual_EventScript_RayquazaNovaInterrupt::
	lockall
	msgbox Residual_Text_NovaRayquaza, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_NOVA_POST_RAYQUAZA, Residual_Text_NovaPre, Residual_Text_NovaPost
	setflag FLAG_NOVA_RAYQUAZA_INTERRUPT
	releaseall
	end

Residual_Text_NovaCelebi:
	.string "NOVA: Crystalwood lake perimeter.\n"
	.string "I race you here too. No help.$"

Residual_Text_NovaRayquaza:
	.string "NOVA: Frostpeak multi-peak snow.\n"
	.string "Beat me before the legend. Rivalry only.$"
```
Residual legendary encounters with competitive Nova interruptions:
- Celebi — Crystalwood Forest lake (perimeter paths, boardwalk density)
- Rayquaza — Frostpeak peaks (multi-peak approaches, snow gradients)
- Darkrai — Duskwood lake (edge paths, lake center)
- Giratina — Black Eclipse purple vortex / castle (outer field through throne room + inner vortex layers)

Gym rematches, Elite Four rematches, Eclipse Arena (Journey-inspired Intensity scaling and companion following). Specialized Gen 1–9 Ace NPCs on residual sites, islands, routes.

## Mid-game highlights (v12.7)
- **Endgame expansion**: Detailed pret-style stubs for all four Elite Four (Resonance/Amplification/Catalyst/Eclipse Core) and Champion Nova final.
- **Black Eclipse / Umbra**: Competitive approach and confrontation stubs locked to vortex gradient and castle.
- **Residual interruptions**: Expanded Nova competitive races at all four residual legendary sites.
- **Gyms 1–8**: Retained full pret-style stubs and Nova races from v12.0–v12.6.
- **Island settlement interiors**: Tidefall and Mistral docks with plank angles, building clusters.
- **Route edges**: Coastal, desert, forest, mountain, and marsh paths with bridge styles and boardwalk densities matching the pixel map.

All character sprites original. Pokémon sprites exclusively from pokesprite + PokéAPI bulk. Map design fully adapted from the official Asterra Region pixel map image.
