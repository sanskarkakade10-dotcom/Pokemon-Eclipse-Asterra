# Route 1 — Nova race (competitive, never supportive)

Geography is the official Asterra pixel map: Aster Haven sits on the southwest bank of the central river. Route 1 runs east across several wooden and stone bridges into Eclipse Haven. Nova is already on the path. She does not wait, heal the player, share items, or explain the shimmer.

```
Route1_EventScript_NovaRace:
    lockall
    applymovement OBJ_EVENT_ID_PLAYER, Movement_PlayerApproachBridge
    waitmovement 0
    playse SE_PIN
    applymovement OBJ_EVENT_ID_NOVA, Movement_NovaLookBack
    waitmovement 0
    msgbox Route1_Text_Nova_DontSlowMe, MSGBOX_DEFAULT
    trainerbattle_single TRAINER_NOVA_ROUTE1, Route1_Text_Nova_PreBattle, Route1_Text_Nova_PostBattle
    msgbox Route1_Text_Nova_LeavesFirst, MSGBOX_DEFAULT
    applymovement OBJ_EVENT_ID_NOVA, Movement_NovaRunTowardEclipseHaven
    waitmovement 0
    removeobject OBJ_EVENT_ID_NOVA
    setflag FLAG_NOVA_ROUTE1_RACE
    setflag FLAG_NOVA_REFUSED_HELP
    releaseall
    end

Route1_Text_Nova_DontSlowMe:
    .string "Nova: You're late.\n"
    .string "The river's flickering purple again.\l"
    .string "I don't care what Lyra thinks it is.\p"
    .string "I'm getting to Eclipse Haven first.\n"
    .string "If you want the road, beat me for it.$"

Route1_Text_Nova_PreBattle:
    .string "Nova: Same generation, the type that\n"
    .string "beats yours. That's all the fairness\l"
    .string "you get.$"

Route1_Text_Nova_PostBattle:
    .string "Nova: …Tch. Don't look so pleased.\n"
    .string "A bridge isn't the League.$"

Route1_Text_Nova_LeavesFirst:
    .string "Nova: I'm not waiting, and I'm not\n"
    .string "sharing Potions. Keep up or don't.$"
```

Nova's party is the type-advantage starter from the player's chosen generation (`AsterraGetRivalStarter`), level 6, plus nothing else. No gift Pokémon, no rival tutorial, no "I'll show you the way."
