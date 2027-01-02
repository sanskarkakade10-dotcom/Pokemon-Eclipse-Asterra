# Fourth Gym — Harbor City (Kael / Steel)

**Map alignment:** Harbor City, major southeastern port with lighthouse on the official Asterra Region pixel map.

**Leader:** Kael  
**Type:** Steel  
**Badge:** Anchor Badge  
**Theme:** Port industry, Eclipse-affected machinery, and industrial resonance with the Eclipse Cycle.

## Pret-style script stubs

```
# Harbor City Gym exterior
lock
faceplayer
msgbox gText_KaelIntro
waitmessage
closemessage
# Check for 3 badges or appropriate flag
compare VAR_BADGES, 3
goto_if_lt HarborGym_NotReady
# Battle setup
trainerbattle_single TRAINER_KAEL, gText_KaelDefeat, gText_KaelPostBattle
# Award badge, set flag FLAG_BADGE04_GET
setflag FLAG_BADGE04_GET
addvar VAR_BADGES, 1
msgbox gText_KaelBadge
waitmessage
closemessage
release
end

HarborGym_NotReady:
msgbox gText_KaelNotReady
waitmessage
closemessage
release
end
```

## Sample dialogue (original, competitive)

- Intro: "The docks don't stop for eclipses. Machinery hums louder when the cycle peaks. Show me if your Pokémon can keep pace with industrial steel."
- Defeat: "Hmph. The anchors hold, but you cut through. Take the Anchor Badge."
- Post: "Nova was here earlier. Said the ports would be his to dominate. He didn't stay to watch me work."

**Team (Gen 1 for current playability):**

- Magnemite Lv 24
- Magnemite Lv 25
- Magneton Lv 26

All Steel-themed where possible within Gen 1 limits. Full Gen 1-9 expansion later.

**Notes:** Continues path after Celestia Highlands. Nova remains strictly competitive; no support. Map fully adapted from provided pixel map image. Pokémon sprites from pokesprite + PokéAPI bulk. Character sprites original.
