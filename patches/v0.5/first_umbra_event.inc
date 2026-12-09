// patches/v0.5/first_umbra_event.inc
// Stub for first major Team Umbra ruins confrontation.
// To be injected into pret event script via overlay tool near Eclipse Ruins entrance.

.include "constants/flags.inc"
.include "constants/vars.inc"

@ Triggered by walking into a specific map tile / object event after reaching Route 3/4.
UmbraRuins_FirstEvent::
	lockall
	msgbox UmbraRuins_Grunt1_Intro, MSGBOX_DEFAULT
	applymovement OBJ_EVENT_ID_GRUNT1, UmbraRuins_MoveGrunt1
	waitmovement 0
	msgbox UmbraRuins_Grunt2_Intro, MSGBOX_DEFAULT
	msgbox UmbraRuins_ArtifactHint, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_UMBRA_GRUNT_1, UmbraRuins_Grunt1_LoseText, 0, UmbraRuins_PostBattle
	goto UmbraRuins_PostBattle

UmbraRuins_PostBattle::
	msgbox UmbraRuins_Grunt_Retreat, MSGBOX_DEFAULT
	setflag FLAG_UMBRA_RUINS_EVENT
	setflag FLAG_ECLIPSE_ARTIFACT_SEEN
	msgbox UmbraRuins_NovaOrLyraHint, MSGBOX_DEFAULT
	releaseall
	end

UmbraRuins_Grunt1_Intro:
	.string "Stop right there!\n"
	.string "These ruins and their Eclipse energy\n"
	.string "belong to Team Umbra."

UmbraRuins_Grunt2_Intro:
	.string "The Artifact fragment is almost free.\n"
	.string "Once we control the Eclipse Cycle,\n"
	.string "ordinary trainers like you won't matter."

UmbraRuins_ArtifactHint:
	.string "See that glowing stone? That's a piece\n"
	.string "of the Eclipse Core. Lyra is too late."

UmbraRuins_Grunt1_LoseText:
	.string "Impossible... the energy was supposed\n"
	.string "to make us stronger!"

UmbraRuins_Grunt_Retreat:
	.string "We'll return with more. The Umbra\n"
	.string "doesn't stop for one child."

UmbraRuins_NovaOrLyraHint:
	.string "You should tell Professor Lyra about\n"
	.string "this. Something ancient is waking."

@ Movement data would go here in full implementation.
UmbraRuins_MoveGrunt1:
	.byte 0xFE @ end placeholder
