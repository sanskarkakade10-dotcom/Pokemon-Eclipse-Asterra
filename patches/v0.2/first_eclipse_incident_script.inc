@ Asterra v0.2 — First Eclipse Incident script template
@ Intended for injection into the post-lab transition map script
@ (e.g., after leaving PalletTown_ProfessorOaksLab toward Route 1 / Aster Haven edge).

@ Pseudocode / pret-style map script outline:
@
@ MapScript_AsterraFirstEclipse::
@ 	map_script MAP_SCRIPT_ON_TRANSITION, Asterra_OnTransition_CheckEclipse
@ 	map_script MAP_SCRIPT_ON_FRAME_TABLE, Asterra_OnFrame_EclipseCutscene
@ 	.byte 0
@
@ Asterra_OnTransition_CheckEclipse:
@ 	goto_if_unset FLAG_ASTERRA_FIRST_ECLIPSE_SEEN, Asterra_StartEclipseCutscene
@ 	end
@
@ Asterra_StartEclipseCutscene:
@ 	@ Darken sky briefly (use existing fade or custom weather if available)
@ 	fadeoutbgm 0
@ 	fadescreen FADE_TO_BLACK
@ 	delay 30
@ 	fadescreen FADE_FROM_BLACK
@ 	@ Trigger nearby wild Pokémon overworld reaction (e.g., face player or play cry)
@ 	applymovement LOCALID_WILD_POKE, Movement_ReactToEclipse
@ 	waitmovement 0
@ 	msgbox Asterra_Text_FirstEclipseObservation, MSGBOX_DEFAULT
@ 	closemessage
@ 	msgbox Asterra_Text_NovaEclipseReaction, MSGBOX_DEFAULT
@ 	closemessage
@ 	setflag FLAG_ASTERRA_FIRST_ECLIPSE_SEEN
@ 	fadeinbgm 0
@ 	end
@
@ @ Variables used:
@ @ VAR_ASTERRA_CHOSEN_GENERATION (permanent, set during starter choice)
@ @ VAR_ASTERRA_CHOSEN_STARTER (permanent)
@ @ FLAG_ASTERRA_FIRST_ECLIPSE_SEEN
@
@ Movement data for reacting Pokémon would be defined in the map's movement table.

@ This file is documentation + injection target for the overlay tools.
@ The apply_v02_starter_integration.py and future incident tools should
@ insert the corresponding map_script calls and text references.
