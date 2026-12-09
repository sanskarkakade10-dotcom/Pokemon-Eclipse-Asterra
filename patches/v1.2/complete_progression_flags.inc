; Complete progression flags and event gates (v1.2)
; All major story and post-game unlocks

; Core story flags
.set FLAG_STARTER_CHOSEN, 0x1000
.set FLAG_FIRST_ECLIPSE_INCIDENT, 0x1001
.set FLAG_BADGE_1, 0x1002
.set FLAG_ARTIFACT_1, 0x1003
.set FLAG_BADGE_2, 0x1004
.set FLAG_ARTIFACT_2, 0x1005
.set FLAG_BADGE_3, 0x1006
.set FLAG_ARTIFACT_3, 0x1007
.set FLAG_BADGE_4, 0x1008
.set FLAG_BADGE_5, 0x1009
.set FLAG_ARTIFACT_4, 0x100A
.set FLAG_ELITE_FOUR_DEFEATED, 0x100B
.set FLAG_IS_CHAMPION, 0x100C
.set FLAG_BLACK_ECLIPSE_AVERTED, 0x100D
.set FLAG_POSTGAME_UNLOCKED, 0x100E

; Legendary catch flags
.set FLAG_CAUGHT_CELEBI_POSTGAME, 0x1010
.set FLAG_CAUGHT_RAYQUAZA, 0x1011
.set FLAG_CAUGHT_DARKRAI, 0x1012
.set FLAG_CAUGHT_GIRATINA, 0x1013

; Example gate check stub
CheckPostgameUnlock::
	checkflag FLAG_IS_CHAMPION
	goto_if_eq 1, UnlockPostgame
	msgbox NotYetChampion, MSGBOX_DEFAULT
	release
	end

UnlockPostgame:
	setflag FLAG_POSTGAME_UNLOCKED
	msgbox PostgameAvailable, MSGBOX_DEFAULT
	release
	end

NotYetChampion:
	.string "The residual Eclipse energy remains sealed.\nOnly the Champion may proceed."

PostgameAvailable:
	.string "The Cycle's echoes open to you, Champion.\nNew challenges await across Asterra."

; Expand with full flag checks for all routes, gyms, and legendaries in pret scripts
