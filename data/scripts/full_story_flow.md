# Full Story Flow — Pokémon Eclipse: Asterra (v8.6)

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

## Mid-game highlights (v8.6 expansion)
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
- **v8.0 additions**: Route 19 full coastal path to Harbor City; Emerald Grove southern ponds and small bridges; Desert Ruins full multi-level interiors and dune approaches; Snowcrest Cave full multi-chamber depths; Black Eclipse outer purple vortex field and forest approaches; post-Champion residual expansions with more competitive Nova interruptions.
- **v8.1 additions**: Detailed competitive Nova races inside all 8 gym interiors locked to building exteriors on the map; deeper residual legendary sites (Celestia temple inner chambers, Frostpeak peak summits, Duskwood lake center, Crystalwood lake depths, Desert Ruins lowest level, Black Eclipse castle throne room).
- **v8.2 additions**: Additional competitive Nova races on remaining routes (Route 5 southern desert edge near Mirage Town, Route 6 Emerald Grove approaches, Route 8 Crystalwood southern, Route 9 Azure Marshes northern, Route 10 Crystalwood northern edges, Route 13 Glacier Pass approaches, Route 14 west coast forests near Aurora, Route 15 Snowcrest Cave / Frostpeak foothills, Route 18 east of Duskwood) and refined forest/marsh paths with more specialized Gen 1-9 NPCs.
- **v8.3 additions**: Refined competitive Nova races on Route 12 central river bridges with exact plank styles, Route 17 Celestia temple multi-level approaches, all island interiors expanded with settlement building counts, Desert Ruins multi-level full interiors with dune patterns, Black Eclipse outer-to-inner vortex gradient transitions, and additional specialized Aces locked to precise landmark pixel clusters.
- **v8.4 additions**: Additional refined competitive Nova races on Seabreeze City lighthouse and coastal building approaches (Route 11), Harbor City multi-building docks and industrial layouts (Route 3/19), Aurora City forest-adjacent warm roof paths (Route 14), Twilight Town dusk-palette building orientations and lighthouse (Route 18/19), small coastal islets near Route 7 and Route 3, and path curvatures through Verdant Forest and Crystalwood with specialized Gen 1-9 NPCs.
- **v8.5 additions**: Refined competitive Nova races on Frostpeak Mountains multi-peak snow density variations and distinct peak shapes, Snowcrest Cave full multi-chamber ice formations and depths, Glacier Pass ice bridges and snow gradients, Stormpeak City building clusters and central layout, Iceveil Town snow-adjacent homes and docks, Route 15 full approaches to Snowcrest Cave / Frostpeak foothills with specialized Ice/Flying NPCs.
- **v8.6 additions**: Refined competitive Nova races on Sunspire Desert full dune patterns and oasis approaches, Mirage Town desert-edge building clusters, Desert Ruins multi-level temple interiors and surrounding dunes, Emerald Grove southern ponds with small bridges and path curvatures, Route 4 western desert approaches near Mirage Town/Desert Ruins, Route 5 southern coastal desert edge, Route 6 Emerald Grove full approaches, Route 7 southern coastal path with islets, with specialized Ground/Rock/Fire/Grass Gen 1-9 NPCs.

## Additional competitive Nova races (v8.6)
[Previous sections from v7.9 through v8.5 retained as-is for continuity.]

- **New v8.6**: Sunspire Desert full dune patterns and oasis approaches: Ground/Rock competitive Nova with Gen 4-9 team across the dunes; pure competition on residual legendary foreshadow sites; Ground and Rock Aces nearby matching dune pixel clusters and sand gradients.
- **New v8.6**: Mirage Town desert-edge building clusters: Fire/Ground competitive Nova with Gen 5-9 team near the town edge; competitive only; Fire Trainers and Aces with Gen 1-9 mixed teams.
- **New v8.6**: Desert Ruins multi-level temple interiors and surrounding dunes: Rock/Psychic competitive Nova with Gen 6-9 team inside multi-level chambers; residual legendary foreshadow without support; Rock Aces and explorers locked to temple pixel details and dune approaches.
- **New v8.6**: Emerald Grove southern ponds with small bridges and path curvatures: Grass/Water competitive Nova with Gen 4-9 team around the ponds and bridges; Grass and Water Aces along the paths matching pixel pond shapes.
- **New v8.6**: Route 4 western desert approaches near Mirage Town and Desert Ruins: Ground/Rock competitive Nova with Gen 4-9 team along the route; specialized Ground and Rock Aces locked to desert path pixels.
- **New v8.6**: Route 5 southern coastal desert edge near Tidefall Island approaches: Rock/Ground competitive Nova with Gen 5-9 team; additional coastal explorers.
- **New v8.6**: Route 6 Emerald Grove full approaches: Grass competitive Nova with Gen 4-9 team; specialized Grass Aces.
- **New v8.6**: Route 7 southern coastal path with small islets: Water/Grass competitive Nova with Gen 5-9 team; island and coastal Aces.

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

## Post-game (expanded v8.6)
Residual legendary encounters locked to landmarks:
- Celebi residual near Crystalwood Forest lake (time-based or post-Champion; Nova competitive commentary if encountered nearby on the perimeter paths or lake depths).
- Rayquaza residual above Frostpeak Mountains peaks (competitive Nova interruption on multi-peak approaches, summits, and snow density variations).
- Darkrai residual in Duskwood lake area (Nova competitive commentary on edge paths and lake center).
- Giratina residual within the purple vortex near Black Eclipse castle (inner ring and throne room competitive Nova).

Gym rematches, Elite Four rematches, and Eclipse Arena (Journey-inspired competitive facility with Intensity scaling and companion following enabled). Additional post-game NPC trainers on islands (Tidefall, Mistral full interiors), forests, marshes, mountains, and vortex with Gen 1-9 teams. More named specialized Aces on all landmarks including gym interiors and remaining routes.

**v8.6 additions**: Expanded residual legendary dialogue stubs with map-specific competitive Nova interruptions on Sunspire Desert dunes, Mirage Town edges, Desert Ruins multi-level interiors, Emerald Grove ponds and bridges, and Routes 4/5/6/7; additional specialized Ground/Rock/Fire/Grass Aces on southern and central landmarks; Journey QoL notes for companion following near all residual sites, gym interiors, islands, deserts, mountains, forests, marshes, caves, and Eclipse Arena progressive teams with Gen 1-9.

All character sprites original. Pokémon sprites exclusively from pokesprite (Gen 7 overview) + PokéAPI bulk. Map fully adapted from provided official pixel map image — no FireRed geometry.
