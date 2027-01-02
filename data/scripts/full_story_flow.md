# Full Story Flow Script Stubs (v7.0)

Original pret-style consolidated sketches covering the complete Eclipse Cycle narrative in Pokémon Eclipse: Asterra.
Strictly competitive non-supportive Nova throughout. Geography locked to the official Asterra Region pixel map image.
Pokémon sprites from pokesprite + PokéAPI bulk; all character sprites original.

## Opening (Aster Haven → Route 1 → Eclipse Haven)

See expanded early_story_events.md for detailed wake-up, Lyra Gen 1-9 starter menu, and Nova's immediate competitive challenge.
Nova always selects the type-advantage counter and races ahead on Route 1 to claim the first Eclipse shimmer near the river bridge.

## Gym 1 — Eclipse Haven / Aurelia (Water)

```
EclipseHaven_Gym_EventScript_AureliaBattle:
    lockall
    faceplayer
    msgbox EclipseHaven_Text_Aurelia_EclipseRiver, MSGBOX_DEFAULT
    // Aurelia: "The river carries the Cycle's pulse. Master its current or be swept aside."
    // Team: progressive Gen 1-9 Water types with Eclipse Resonance expression.
    trainerbattle_single TRAINER_AURELIA_1, EclipseHaven_Text_Aurelia_Pre, EclipseHaven_Text_Aurelia_Post
    setflag FLAG_BADGE01_GET
    // Nova appears outside after, already heading toward Seabreeze without waiting.
    // Nova: "I cleared the river path first. Catch up if you can."
    releaseall
    end
```

## Gym 2 — Seabreeze City / Maren (Flying)

```
Seabreeze_Gym_EventScript_MarenBattle:
    lockall
    faceplayer
    msgbox Seabreeze_Text_Maren_LighthouseCycle, MSGBOX_DEFAULT
    // Maren: "The lighthouse beacon reads the Cycle's winds. Soar with them or fall."
    trainerbattle_single TRAINER_MAREN_1, Seabreeze_Text_Maren_Pre, Seabreeze_Text_Maren_Post
    setflag FLAG_BADGE02_GET
    // Nova races to the docks immediately after, challenges, then heads west without route advice.
    // Nova: "The coastal path is mine. Don't expect me to wait."
    releaseall
    end
```

## Gym 3 — Celestia Highlands / Solene (Psychic)

```
Celestia_Gym_EventScript_SoleneBattle:
    lockall
    faceplayer
    msgbox Celestia_Text_Solene_TempleStairs, MSGBOX_DEFAULT
    // Solene: "The temple stairs hold ancient Cycle records. Only the focused may ascend."
    trainerbattle_single TRAINER_SOLENE_1, Celestia_Text_Solene_Pre, Celestia_Text_Solene_Post
    setflag FLAG_BADGE03_GET
    // Nova independently claims residual energy on the stairs first.
    // Nova: "I reached the temple peak before you. The records confirm my lead."
    releaseall
    end
```

## Gym 4 — Harbor City / Kael (Steel)

```
Harbor_Gym_EventScript_KaelBattle:
    lockall
    faceplayer
    msgbox Harbor_Text_Kael_DockIndustry, MSGBOX_DEFAULT
    // Kael: "The port's machinery answers the Cycle's pulse. Bend steel to your will or be crushed."
    trainerbattle_single TRAINER_KAEL_1, Harbor_Text_Kael_Pre, Harbor_Text_Kael_Post
    setflag FLAG_BADGE04_GET
    // Nova claims residual energy near the lighthouse then races north without waiting.
    // Nova: "The docks are secured. The next path is already mine."
    releaseall
    end
```

## Gym 5 — Iceveil Town / Frost (Ice)

```
Iceveil_Gym_EventScript_FrostBattle:
    lockall
    faceplayer
    msgbox Iceveil_Text_Frost_MountainIsolation, MSGBOX_DEFAULT
    // Frost: "Frostpeak's silence holds the Cycle's chill. Endure the cold or freeze."
    trainerbattle_single TRAINER_FROST_1, Iceveil_Text_Frost_Pre, Iceveil_Text_Frost_Post
    setflag FLAG_BADGE05_GET
    // Nova pushes alone into Glacier Pass and Snowcrest Cave approaches.
    // Nova: "I entered the pass first. The mountains answer only the strongest."
    releaseall
    end
```

## Gym 6 — Stormpeak City / Vesper (Electric)

```
Stormpeak_Gym_EventScript_VesperBattle:
    lockall
    faceplayer
    msgbox Stormpeak_Text_Vesper_PurpleApproach, MSGBOX_DEFAULT
    // Vesper: "Storm energy feeds the approaching Black Eclipse. Channel it or be consumed."
    trainerbattle_single TRAINER_VESPER_1, Stormpeak_Text_Vesper_Pre, Stormpeak_Text_Vesper_Post
    setflag FLAG_BADGE06_GET
    // Nova races toward the purple field on Route 16.
    // Nova: "The field calls. I won't wait for you to catch the storm."
    releaseall
    end
```

## Gym 7 — Twilight Town / Liora (Dark)

```
Twilight_Gym_EventScript_LioraBattle:
    lockall
    faceplayer
    msgbox Twilight_Text_Liora_DuskwoodShadows, MSGBOX_DEFAULT
    // Liora: "Duskwood's shadows hide Cycle myths. Face the dark or be lost."
    trainerbattle_single TRAINER_LIORA_1, Twilight_Text_Liora_Pre, Twilight_Text_Liora_Post
    setflag FLAG_BADGE07_GET
    // Nova non-supportive race through the purple Duskwood trees and lake.
    // Nova: "I crossed the forest first. The shadows favor the determined."
    releaseall
    end
```

## Gym 8 — Aurora City / Helios (Fire)

```
Aurora_Gym_EventScript_HeliosBattle:
    lockall
    faceplayer
    msgbox Aurora_Text_Helios_NorthernLight, MSGBOX_DEFAULT
    // Helios: "Aurora's light burns with Cycle history. Master the flame or be extinguished."
    trainerbattle_single TRAINER_HELIOS_1, Aurora_Text_Helios_Pre, Aurora_Text_Helios_Post
    setflag FLAG_BADGE08_GET
    // Final pre-League competitive Nova challenge near the colorful buildings and mountain edge.
    // Nova: "The last badge is claimed. The League is my destination. Match me or fall behind."
    releaseall
    end
```

## Elite Four (original Eclipse Cycle themes)

```
League_EventScript_EliteFour1:
    lockall
    faceplayer
    msgbox League_Text_E4_1_CyclePulse, MSGBOX_DEFAULT
    // E4-1: "The Cycle's first pulse tested the river and coasts. You have reached here, but strength is proven alone."
    trainerbattle_single TRAINER_E4_1, League_Text_E4_1_Pre, League_Text_E4_1_Post
    releaseall
    end

League_EventScript_EliteFour2:
    lockall
    faceplayer
    msgbox League_Text_E4_2_TempleRecords, MSGBOX_DEFAULT
    // E4-2: "The highlands hold records older than the Cycle itself. Only the resolute pass."
    trainerbattle_single TRAINER_E4_2, League_Text_E4_2_Pre, League_Text_E4_2_Post
    releaseall
    end

League_EventScript_EliteFour3:
    lockall
    faceplayer
    msgbox League_Text_E4_3_StormAndShadow, MSGBOX_DEFAULT
    // E4-3: "Storm and shadow feed the approaching Eclipse. Channel them or be consumed."
    trainerbattle_single TRAINER_E4_3, League_Text_E4_3_Pre, League_Text_E4_3_Post
    releaseall
    end

League_EventScript_EliteFour4:
    lockall
    faceplayer
    msgbox League_Text_E4_4_FinalFlame, MSGBOX_DEFAULT
    // E4-4: "The final flame of Aurora burns away weakness. Endure or be extinguished before the Champion."
    trainerbattle_single TRAINER_E4_4, League_Text_E4_4_Pre, League_Text_E4_4_Post
    releaseall
    end
```

## League and Champion Nova

```
League_EventScript_ChampionNova:
    lockall
    msgbox League_Text_Nova_ChampionClaim, MSGBOX_DEFAULT
    // Nova: "I reached the League first. The Cycle's strength belongs to the one who takes it. Prove you can match me."
    // No supportive lines. Full progressive team with Eclipse Mega/Dynamax/Z expressions.
    trainerbattle_single TRAINER_NOVA_CHAMPION, League_Text_Nova_PreFinal, League_Text_Nova_PostFinal
    setflag FLAG_IS_CHAMPION
    // Umbra confrontation follows in Black Eclipse Zone castle.
    releaseall
    end
```

## Black Eclipse Zone / Umbra Resolution

Tied to the purple energy vortex (significant extent surrounding the multi-towered castle, with layered particle density and outer-to-inner gradient) on the official pixel map.
Original Eclipse Cycle ideology confrontation inside the castle throne room. Residual legendaries (Celebi, Rayquaza, Darkrai, Giratina) appear only in post-game near the purple field, Frostpeak peaks, temple stairs, and Duskwood.

## Additional Route-Specific Competitive Nova Races (v7.0 refined)

- Route 11 / Seabreeze coastal: Nova claims first lighthouse residual energy then races west without waiting.
- Route 12 / central river bridges: Nova crosses the highland-approach bridge first (wooden/stone plank styles noted on map) and challenges near the temple overlook.
- Route 13 / Crystalwood Forest edge: Nova races through the lake clearing alone (central blue lake placement).
- Route 14 / western Aurora approach: Nova races through the forest edge near colorful buildings first.
- Route 15 / Frostpeak mountain path: Nova pushes into Snowcrest Cave approaches first.
- Route 16 / purple mountain approach: Nova enters the energy field periphery alone (vortex gradient transition).
- Route 17 / central highlands: Nova claims residual near the temple multi-level stairs first.
- Route 18 / Duskwood transition: Nova non-supportive challenge near the purple trees and lake edge.
- Route 19 / Azure Marshes: Nova races through the marsh paths claiming residual shimmer.
- Route 4 / Sunspire Desert: Nova claims Desert Ruins residual first then heads east (dune patterns).
- Route 7 / southern coastal: Nova crosses the southern bridge first.
- Route 3 / Harbor docks: Nova claims residual near the industrial buildings and lighthouse first.
- Route 5 / desert edge: Nova races the sandy path near Mirage Town alone.
- Route 6 / Emerald Grove: Nova crosses the pond network bridges first.
- Route 8 / Crystalwood southern: Nova claims residual at the forest edge.
- Route 9 / Azure Marshes edge: Nova races the boardwalk network.
- Route 10 / Crystalwood northern: Nova claims the northern lake perimeter.

## Expanded NPC Trainer Interactions (v7.0)

Additional named trainers with Gen 1-9 mixed teams placed on routes and areas matching the official pixel map:
- Crystalwood Forest Ace (Psychic/Fairy Gen 6-9) near the central lake.
- Duskwood Shadow Trainer (Dark/Ghost Gen 5-7) near the lake.
- Sunspire Desert Ruins Guardian (Ground/Rock Gen 3-8).
- Frostpeak Peak Climber (Ice/Dragon Gen 4-9).
- Harbor Dock Worker (Steel/Water Gen 1-6).
- Aurora Forest Ranger (Fire/Grass Gen 2-8) near Route 14 edge.
- Celestia Overlook Scholar (Psychic/Flying Gen 1-9) on Route 17.
- Tidefall Island Dock Ace (Water/Flying Gen 3-7).
- Mistral Isle Lighthouse Keeper (Electric/Water Gen 2-6).
- Black Eclipse Vortex Edge Trainer (Dark/Poison Gen 4-9).
- All strictly competitive; no supportive dialogue. Eclipse Resonance expressions possible in post-game.

## Island-Specific Competitive Events (v7.0 expanded interiors)

```
Tidefall_EventScript_NovaRace:
    lockall
    msgbox Tidefall_Text_NovaIslandClaim, MSGBOX_DEFAULT
    // Nova: "I reached the dock first. The island's residual shimmer is mine."
    // Competitive challenge; no support. Dock faces mainland as on map (precise angle and plank style).
    // Expanded: settlement interiors with building clusters and residual in the main house.
    releaseall
    end

Mistral_EventScript_NovaRace:
    lockall
    msgbox Mistral_Text_NovaLighthouse, MSGBOX_DEFAULT
    // Nova: "The lighthouse residual is claimed. Don't expect guidance across the water."
    // Expanded: settlement interiors with exact dock angles and building roof colors.
    releaseall
    end
```

## Post-Game Residual Encounters (v7.0 deeper chambers)

- Celebi residual near Celestia temple stairs and inner chambers: competitive Nova race possible; no support. Exact stair counts noted.
- Rayquaza residual on Frostpeak peaks / Glacier Pass summits: Nova claims first approach. Snow pixel gradients and multi-peak shapes.
- Darkrai residual in Duskwood lake shadows and lake center.
- Giratina residual within the purple vortex surrounding the Black Eclipse castle (inner ring layers and throne room).
- Additional residual shimmer on Tidefall Island and Mistral Isle docks and settlement interiors for side post-game exploration.
- All post-game rematches and Eclipse Arena use Journey-inspired scaling from the referenced gba.

## Notes

- All dialogue original; landmarks (central river with multiple bridges of specific styles, temple stairs and multi-level detail, lighthouses, purple field/castle with vortex layers, forests with lakes of specific sizes, desert ruins and dunes, islands with dock angles, Frostpeak Mountains, Glacier Pass, Snowcrest Cave, Poké Ball title banner, compass rose) match the provided map image exactly.
- Journey-inspired QoL (Intensity scaling, Companion following, Eclipse Arena, open-world elements, customization) designed for post-League and adapted from the referenced journey-v1.0.3.gba.
- Full playable geometry, Gen 2-9 battles, original character pixels, and Eclipse engine hooks remain production track (see COMPLETE_STATUS.md).
