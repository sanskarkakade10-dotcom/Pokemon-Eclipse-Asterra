# Full Story Flow — Pokémon Eclipse: Asterra (v12.1)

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

## Gyms 3–8 (map-locked)
- **Celestia Highlands / Solene (Psychic)** — temple multi-level stairs
- **Harbor City / Kael (Steel)** — docks and industrial layouts
- **Iceveil Town / Frost (Ice)** — snow-adjacent homes, Frostpeak foothills
- **Stormpeak City / Vesper (Electric)** — mountain city clusters
- **Twilight Town / Liora (Dark)** — dusk-palette buildings, lighthouse
- **Aurora City / Helios (Fire)** — forest-adjacent warm roofs

Each gym has interior competitive Nova race stubs locked to building exteriors on the official pixel map.

## Mid-game highlights (v12.1)
- **Gym 2 expansion**: Full pret-style stubs for Seabreeze lighthouse race and Maren gym entry.
- **All 8 gym interiors**: Competitive Nova races inside gym buildings locked to exterior styles on the official pixel map.
- **Residual legendary site full chambers**: Celestia temple inner tiers (stair counts), Frostpeak multi-peak summits (snow gradients), Duskwood lake center, Crystalwood lake depths, Desert Ruins lowest levels, Black Eclipse castle throne room + inner vortex.
- **Island settlement interiors**: Tidefall and Mistral docks with plank angles, building clusters.
- **Route edges**: Coastal, desert, forest, mountain, and marsh paths with bridge styles and boardwalk densities matching the pixel map.

## Additional competitive Nova races
Retained from v11.x / v12.0: residual chambers, island docks, Emerald Grove ponds, Route 19 coastal path, Routes 5–10 / 14 edges, all gym interiors.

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

## Post-game
Residual legendary encounters locked to landmarks:
- Celebi — Crystalwood Forest lake (Nova competitive commentary on perimeter)
- Rayquaza — Frostpeak peaks (Nova interruption on multi-peak approaches)
- Darkrai — Duskwood lake (Nova on edge paths)
- Giratina — Black Eclipse purple vortex / castle (outer field through throne room)

Gym rematches, Elite Four rematches, Eclipse Arena (Journey-inspired Intensity scaling and companion following). Specialized Gen 1–9 Ace NPCs on residual sites, islands, routes.

All character sprites original. Pokémon sprites exclusively from pokesprite + PokéAPI bulk. Map design fully adapted from the official Asterra Region pixel map image.
