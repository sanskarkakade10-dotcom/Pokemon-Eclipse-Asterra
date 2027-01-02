# Post-Fourth Gym Events — Competitive Nova

**Trigger location:** Route toward Iceveil Town / Glacier Pass (northern mountain approach on official Asterra pixel map).

**Event:** Competitive Nova encounter after obtaining the Anchor Badge.

## Script stub

```
# Route event after FLAG_BADGE04_GET
lock
faceplayer
msgbox gText_NovaPostHarbor
waitmessage
closemessage
# Competitive challenge, no support
trainerbattle_single TRAINER_NOVA_POST4, gText_NovaPost4Defeat, gText_NovaPost4After
msgbox gText_NovaLeaves
waitmessage
closemessage
release
end
```

## Dialogue (strictly competitive, non-supportive)

- "Four badges. Harbor's steel didn't hold you. The mountains will freeze slower trainers. I'll clear Iceveil first."
- Defeat: "Again. The cycle tests everyone. Don't expect a hand from me when the frost hits."
- After: Nova leaves without assistance or encouragement.

**Notes:** Reinforces original story. Nova never supports the player. Continues progression on the official map path toward northern mountains and Black Eclipse approaches.
