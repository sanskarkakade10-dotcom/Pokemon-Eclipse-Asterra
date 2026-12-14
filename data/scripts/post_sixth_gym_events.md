# Post-Sixth Gym Events — Competitive Nova

**Trigger:** After Tempest Badge (Stormpeak), on northern mountain routes approaching Iceveil / Frostpeak or toward Twilight / Aurora.

## Script Stub

```
// Route encounter (e.g. Route 15 or 16)
checkflag FLAG_BADGE06_GET
goto_if_unset PostSixth_Skip
checkflag FLAG_NOVA_POST_SIXTH
goto_if_set PostSixth_Skip

// Nova appears
faceplayer
msgbox Nova_PostSixth_Intro
trainerbattle_single TRAINER_NOVA_6, Nova_PostSixth_Defeat, Nova_PostSixth_Post
setflag FLAG_NOVA_POST_SIXTH
releaseall

Nova_PostSixth_Intro:
.string "You have the Tempest Badge. Impressive,\n"
.string "but temporary.\p"
.string "The Black Eclipse Zone is close. I will reach\n"
.string "the League first and claim the Cycle's power.\p"
.string "This is not a team-up. Face me."

Nova_PostSixth_Defeat:
.string "You won this time. Do not expect it again.\n"
.string "I will be stronger when we meet at the League."

Nova_PostSixth_Post:
.string "Team Umbra is gathering near the Zone.\n"
.string "I will stop them myself if they interfere\n"
.string "with my challenge."
```

Nova remains strictly competitive; no supportive dialogue or assistance.
