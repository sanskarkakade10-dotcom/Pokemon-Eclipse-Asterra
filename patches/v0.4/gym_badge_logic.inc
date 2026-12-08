// patches/v0.4/gym_badge_logic.inc
// Stub for Aster Haven Gym badge award after Captain Mira.
// To be injected into pret event script via overlay tool.

.include "constants/flags.inc"
.include "constants/badges.inc"

@ After gym leader battle win:
GymMira_PostBattle::
	msgbox GymMira_AfterText, MSGBOX_DEFAULT
	callnative GiveLeafBadge
	setflag FLAG_BADGE01_GET   @ Leaf Badge flag (adjust to pret constants)
	setflag FLAG_ROUTE2_UNLOCK @ Example: unlock next area
	msgbox GymMira_UmbraHint, MSGBOX_DEFAULT
	release
	end

GymMira_AfterText:
	.string "Impressive. The Leaf Badge is yours.\n"
	.string "...Those dark-cloaked figures studying\n"
	.string "the glowing trees... be careful on the road ahead."

GymMira_UmbraHint:
	.string "If you see anyone in black cloaks near the ruins,\n"
	.string "report it to Professor Lyra in Lumina Rest."

@ Native or script call to actually give the badge item / set badge bit.
@ Full implementation depends on pret badge system.
