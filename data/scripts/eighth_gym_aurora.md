# Eighth Gym — Aurora City (Helios / Fire)

**Location:** Aurora City (northwestern coastal city on the official Asterra Region pixel map).

**Leader:** Helios  
**Type:** Fire  
**Badge:** Dawn Badge  
**Theme:** Northern coastal light phenomena tied to Eclipse history.

## Script Stubs (pret-style)

```
// Event: Gym entrance
msgbox AuroraGym_GuideText
lockall

// Leader Helios
faceplayer
msgbox Helios_Intro, MSGBOX_DEFAULT
// Competitive dialogue: "Aurora light is born from the same Cycle that darkens the world. Face my flame."
trainerbattle_single TRAINER_HELIOS, Helios_Defeat, Helios_DefeatPost
setflag FLAG_BADGE08_GET
msgbox Helios_PostBattle
releaseall

Helios_Intro:
.string "The dawn over Aurora City reveals the Eclipse\n"
.string "Cycle's dual nature. Light and shadow are one.\p"
.string "I train in fire born of that light. Show me\n"
.string "you can withstand the Cycle's intensity."

Helios_Defeat:
.string "Your spirit burns brighter. The Dawn Badge\n"
.string "is yours."

Helios_DefeatPost:
.string "With eight badges you approach the League\n"
.string "near the Black Eclipse Zone. Nova will be\n"
.string "waiting to measure your strength."
```

Sample team (Gen 1 for playability; design notes for Gen 1-9 mix including Cinderace, Charizard Mega, etc.):
- Charmander / Vulpix / Arcanine (as in gym_leaders.json)
