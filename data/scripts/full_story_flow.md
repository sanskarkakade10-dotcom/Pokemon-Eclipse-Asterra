# Full Story Flow — Pokémon Eclipse: Asterra (v8.3)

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

## Mid-game highlights (v8.3 expansion)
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

## Additional competitive Nova races (v8.3)
- **New v7.9**: Verdant Forest central lake full boardwalk perimeter: Grass-focused competitive Nova with Gen 4-9 team circling the lake boardwalks; comments on the dense tree coverage without offering any encounter tips; nearby Bug Catchers and Grass Aces with Gen 1-9 teams.
- **New v7.9**: Azure Marshes complete boardwalk and pond network: Expanded Water/Grass Nova races across the full boardwalk paths and small ponds; competitive only, notes the marsh resonance without path advice; Water Aces and marsh explorers with mixed Gen 1-9.
- **New v7.9**: Crystalwood Forest large irregular lake full perimeter paths: Mixed Gen 5-9 Nova race along the complete lake edge; refuses any shared data on surrounding wild encounters; Psychic and Grass Aces nearby.
- **New v7.9**: Duskwood eastern lake edge and surrounding paths: Dark/Ghost competitive Nova with Gen 5-9 team near the circular lake; competitive interruptions only; Dark and Ghost Aces with Gen 1-9 mixed teams.
- **New v7.9**: Glacier Pass complete interior path from Iceveil to Stormpeak: Expanded Ice-type Nova races through the full pass interior; residual legendary foreshadow, competitive only; Ice Aces and boarders with Gen 1-9.
- **New v7.9**: Snowcrest Cave entrance and multi-chamber depths: Ice competitive Nova with Gen 6-9 team at the entrance and inside chambers; residual legendary foreshadow near depths, no support.
- **New v7.9**: Frostpeak Mountains multi-peak approaches and snow fields: High-level Ice/Flying competitive Nova challenges across multiple peaks and snow fields; comments on the snow gradients without alliance talk; Ice and Flying Aces.
- **New v7.9**: Black Eclipse Zone inner purple vortex ring and multi-towered castle courtyard approach: Dark/Ghost competitive Nova with Gen 8-9 team in the dense inner vortex and courtyard; comments on Umbra and castle towers without any supportive talk.
- **New v7.9**: Tidefall Island and Mistral Isle full settlement interiors and dock areas: Late-game competitive Nova challenges with Gen 7-9 teams inside settlements and at docks; emphasizes isolation and pure competition, no residual threat alliance; island settlers and specialized Aces.
- **New v8.0**: Route 19 full coastal path approaching Harbor City docks and lighthouse: Water/Steel competitive Nova race with Gen 6-9 team along the southeast coast; comments on the lighthouse and docks without path or encounter advice; nearby Sailors and Engineers with Gen 1-9.
- **New v8.0**: Emerald Grove southern ponds, small bridges, and coastal islets on Route 7: Grass/Flying competitive Nova with Gen 5-9 team circling the ponds; refuses any shared data; Grass and Flying Aces nearby.
- **New v8.0**: Desert Ruins full multi-level temple interiors and surrounding dune approaches in Sunspire Desert: Rock/Ground competitive Nova with Gen 6-9 team inside the multi-level structure; residual legendary foreshadow, competitive only; Ruin Maniacs and Rock Aces.
- **New v8.0**: Snowcrest Cave full multi-chamber depths beyond entrance: Expanded Ice competitive Nova with Gen 7-9 team in the deeper chambers; residual legendary foreshadow near the deepest points, no support or tips.
- **New v8.0**: Black Eclipse Zone outer purple vortex field and surrounding forest approaches on Route 16: Dark/Ghost competitive Nova with Gen 7-9 team in the outer field gradient; comments on the vortex particle density without any alliance or supportive talk; Umbra grunts and Dark Aces.
- **New v8.0**: Post-Champion residual expansions: Additional competitive Nova interruptions at all residual legendary sites with map-specific dialogue locked to exact landmark positions (lake boardwalks, multi-peak approaches, vortex outer field, desert temple levels, cave depths).
- **New v8.1**: Eclipse Haven Gym interior (Aurelia water channels): Water competitive Nova race with Gen 5-9 team inside the central blue structure; comments on the river resonance without any tips; nearby Water Aces.
- **New v8.1**: Seabreeze Gym interior (Maren wind platforms): Flying competitive Nova with Gen 5-9 team on elevated platforms matching coastal building style; no support.
- **New v8.1**: Celestia Highlands Gym interior (Solene temple chambers): Psychic competitive Nova with Gen 6-9 team in multi-level inner chambers beyond the stairs; residual foreshadow, competitive only.
- **New v8.1**: Harbor City Gym interior (Kael industrial floors): Steel competitive Nova with Gen 6-9 team on multi-floor industrial layout matching docks exterior; Engineers nearby.
- **New v8.1**: Iceveil Gym interior (Frost ice chambers): Ice competitive Nova with Gen 6-9 team in snow-adjacent chambers; residual legendary foreshadow.
- **New v8.1**: Stormpeak Gym interior (Vesper storm platforms): Electric competitive Nova with Gen 7-9 team on dynamic platforms; no alliance talk.
- **New v8.1**: Twilight Town Gym interior (Liora dusk halls): Dark competitive Nova with Gen 7-9 team in shadowed halls matching dusk palette; competitive interruptions only.
- **New v8.1**: Aurora City Gym interior (Helios solar chamber): Fire competitive Nova with Gen 7-9 team in warm chamber matching roof styles; pure competition.
- **New v8.1**: Deeper residual sites: Celestia temple inner chambers, Frostpeak peak summits, Duskwood lake center, Crystalwood lake depths, Desert Ruins lowest level, Black Eclipse castle throne room — all with map-specific competitive Nova interruptions and residual legendary ties, no support.
- **New v8.2**: Route 5 southern desert edge near Mirage Town: Ground/Rock competitive Nova with Gen 4-9 team along the sandy path; comments on the desert dunes without tips; nearby Ruin Maniacs and Ground Aces.
- **New v8.2**: Route 6 Emerald Grove approaches and small bridges: Grass/Flying competitive Nova with Gen 5-9 team; refuses shared encounter data; Grass and Flying Aces nearby.
- **New v8.2**: Route 8 Crystalwood southern edges: Mixed Gen 5-9 Nova race along forest paths; competitive only; Psychic and Grass Aces.
- **New v8.2**: Route 9 Azure Marshes northern boardwalks: Water/Grass competitive Nova with Gen 5-9 team across the marsh paths; notes resonance without advice; Water Aces.
- **New v8.2**: Route 10 Crystalwood northern edges and lake approaches: Mixed Gen 6-9 Nova; no support; nearby Aces.
- **New v8.2**: Route 13 Glacier Pass approaches: Ice competitive Nova with Gen 6-9 team; residual foreshadow; Ice Aces.
- **New v8.2**: Route 14 west coast forests near Aurora: Grass/Flying competitive Nova with Gen 6-9; pure competition; Flying Aces.
- **New v8.2**: Route 15 Snowcrest Cave / Frostpeak foothills: Ice/Flying competitive Nova with Gen 7-9; no alliance; Ice and Flying Aces.
- **New v8.2**: Route 18 east of Duskwood: Dark/Ghost competitive Nova with Gen 6-9 team along the path; competitive interruptions only; Dark and Ghost Aces.
- **New v8.3**: Route 12 central river multi-bridge crossings with wooden and stone plank styles: Mixed Gen 5-9 competitive Nova races on each distinct bridge; comments on river resonance and bridge counts without tips; nearby mixed-type Aces with Gen 1-9 teams.
- **New v8.3**: Route 17 Celestia Highlands temple multi-level stairs and approaches: Psychic competitive Nova with Gen 6-9 team ascending the tiers; residual foreshadow, no support; Psychic Aces at each tier matching tree density.
- **New v8.3**: Tidefall Island and Mistral Isle expanded settlement interiors with exact building counts and dock angles: Late-game Gen 7-9 competitive Nova challenges inside all structures and at precise dock orientations; emphasizes pure competition, no alliance; specialized island Aces.
- **New v8.3**: Desert Ruins multi-level full interiors with detailed dune pattern approaches: Rock/Ground competitive Nova with Gen 7-9 team on each temple level and dune edges; residual legendary foreshadow, competitive only; Ruin Maniacs and Rock Aces locked to pixel clusters.
- **New v8.3**: Black Eclipse Zone outer-to-inner purple vortex gradient transitions and forest approaches: Dark/Ghost competitive Nova with Gen 8-9 team across the gradient layers; comments on particle density and castle tower heights without supportive talk; Umbra grunts and Dark Aces.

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

## Post-game (expanded v8.3)
Residual legendary encounters locked to landmarks:
- Celebi residual near Crystalwood Forest lake (time-based or post-Champion; Nova competitive commentary if encountered nearby on the perimeter paths or lake depths).
- Rayquaza residual above Frostpeak Mountains peaks (competitive Nova interruption on multi-peak approaches and summits).
- Darkrai residual in Duskwood lake area (Nova competitive commentary on edge paths and lake center).
- Giratina residual within the purple vortex near Black Eclipse castle (inner ring and throne room competitive Nova).

Gym rematches, Elite Four rematches, and Eclipse Arena (Journey-inspired competitive facility with Intensity scaling and companion following enabled). Additional post-game NPC trainers on islands (Tidefall, Mistral full interiors), forests, marshes, mountains, and vortex with Gen 1-9 teams. More named specialized Aces on all landmarks including gym interiors and remaining routes.

**v8.3 additions**: Expanded residual legendary dialogue stubs with map-specific competitive Nova interruptions on refined route bridges, temple tiers, island docks, desert levels, and vortex gradients; additional specialized Aces of all types on Routes 12/17 and island/desert/vortex landmarks; Journey QoL notes for companion following near all residual sites, gym interiors, islands, deserts, mountains, forests, marshes, caves, and Eclipse Arena progressive teams with Gen 1-9.

All character sprites original. Pokémon sprites exclusively from pokesprite (Gen 7 overview) + PokéAPI bulk. Map fully adapted from provided official pixel map image — no FireRed geometry.
