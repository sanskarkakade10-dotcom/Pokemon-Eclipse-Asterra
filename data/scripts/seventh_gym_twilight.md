# Seventh Gym — Twilight Town (Liora / Dark)

**Location:** Twilight Town (eastern coastal town on the official Asterra Region pixel map).

**Leader:** Liora  
**Type:** Dark  
**Badge:** Dusk Badge  
**Theme:** Eastern coastal shadows and Eclipse Cycle myths.

## Script Stubs (pret-style)

```
// Event: Gym entrance
msgbox TwilightGym_GuideText
lockall
// ... flag checks for previous badges

// Leader Liora
faceplayer
msgbox Liora_Intro, MSGBOX_DEFAULT
// Competitive dialogue: "The dusk hides more than shadows. Show me if your light can pierce the Eclipse Cycle."
trainerbattle_single TRAINER_LIORA, Liora_Defeat, Liora_DefeatPost
// Award Dusk Badge
setflag FLAG_BADGE07_GET
msgbox Liora_PostBattle
releaseall

Liora_Intro:
.string "Welcome to Twilight Town. The Eclipse Cycle\n"
.string "casts long shadows here. I will not hold back.\p"
.string "Prove you understand darkness without\n"
.string "being consumed by it."

Liora_Defeat:
.string "Your resolve cuts through the dusk.\n"
.string "Take the Dusk Badge."

Liora_DefeatPost:
.string "Team Umbra seeks the shadows for control.\n"
.string "Do not let them rewrite the Cycle."
```

Sample team (Gen 1 for playability; design notes for Gen 1-9 mix including Absol, Darkrai-themed, etc.):
- Zubat / Golbat / Hypno (as in gym_leaders.json)
