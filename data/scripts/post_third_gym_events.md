# Post-Third Gym Events — Competitive Nova

**Trigger location:** Route toward Harbor City (southeastern coastal approach on official Asterra pixel map).

**Event:** Competitive Nova encounter after obtaining the Astral Badge.

## Script stub

```
# Route event after FLAG_BADGE03_GET
lock
faceplayer
msgbox gText_NovaPostCelestia
waitmessage
closemessage
# Competitive challenge, no support
trainerbattle_single TRAINER_NOVA_POST3, gText_NovaPost3Defeat, gText_NovaPost3After
msgbox gText_NovaLeaves
waitmessage
closemessage
release
end
```

## Dialogue (strictly competitive, non-supportive)

- "Three badges. The highlands didn't slow you. Harbor City's steel won't either—for me. I'll take the next one before you do."
- Defeat: "Again. Fine. The cycle favors the prepared. Don't expect me to wait."
- After: Nova leaves without assistance or encouragement.

**Notes:** Reinforces original story. Nova never supports the player. Continues progression on the official map path.
