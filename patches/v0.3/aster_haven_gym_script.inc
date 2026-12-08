@ Aster Haven Gym — entry and post-battle stub (v0.3 scaffold)

AsterHavenGym_Entry::
	lockall
	msgbox AsterHavenGym_LeaderIntro, MSGBOX_DEFAULT
	releaseall
	end

AsterHavenGym_LeaderIntro:
	.string "Captain Mira: The plants have been glowing at night\n"
	.string "ever since the Eclipse. Are you ready to face them?"

AsterHavenGym_PostBattle::
	lockall
	msgbox AsterHavenGym_AfterText, MSGBOX_DEFAULT
	@ TODO: award Leaf Badge, set flag
	releaseall
	end

AsterHavenGym_AfterText:
	.string "Mira: You've earned the Leaf Badge.\n"
	.string "Those cloaked figures near the glowing trees...\n"
	.string "I don't trust them. Watch yourself on Route 2."
