@ Asterra v0.2 — First Eclipse Incident script template
@ Intended for injection into the post-lab transition map script
@ (e.g., after leaving PalletTown_ProfessorOaksLab toward Route 1 / Aster Haven edge).

@ Full pret-style map script outline for the Eclipse observation cutscene:

MapScript_AsterraFirstEclipse::
	map_script MAP_SCRIPT_ON_TRANSITION, Asterra_OnTransition_CheckEclipse
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Asterra_OnFrame_EclipseCutscene
	.byte 0

Asterra_OnTransition_CheckEclipse:
	goto_if_unset FLAG_ASTERRA_FIRST_ECLIPSE_SEEN, Asterra_PrepareEclipseCutscene
	end

Asterra_PrepareEclipseCutscene:
	@ Optional: set temporary vars or lock player if needed
	setvar VAR_TEMP_0, 1
	end

Asterra_OnFrame_EclipseCutscene:
	map_script_2 VAR_TEMP_0, 1, Asterra_RunEclipseCutscene
	.2byte 0

Asterra_RunEclipseCutscene:
	lockall
	setvar VAR_TEMP_0, 0
	@ Darken sky briefly
	fadeoutbgm 0
	fadescreen FADE_TO_BLACK
	delay 40
	fadescreen FADE_FROM_BLACK
	@ Trigger nearby wild Pokémon overworld reaction
	applymovement LOCALID_WILD_POKE, Movement_ReactToEclipse
	waitmovement 0
	playmoncry SPECIES_PIDGEY, CRY_MODE_NORMAL
	waitmoncry
	msgbox Asterra_Text_FirstEclipseObservation, MSGBOX_DEFAULT
	closemessage
	msgbox Asterra_Text_NovaEclipseReaction, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_ASTERRA_FIRST_ECLIPSE_SEEN
	fadeinbgm 0
	releaseall
	end

@ Movement data for reacting Pokémon
Movement_ReactToEclipse:
	face_player
	emote_exclamation_mark
	delay_16
	walk_in_place_fast_down
	step_end

@ Variables / flags used:
@ VAR_ASTERRA_CHOSEN_GENERATION (permanent, set during starter choice)
@ VAR_ASTERRA_CHOSEN_STARTER (permanent)
@ FLAG_ASTERRA_FIRST_ECLIPSE_SEEN
@ VAR_TEMP_0 (temporary frame trigger)

@ This file is documentation + injection target for the overlay tools.
@ The apply_v02_starter_integration.py and future incident tools should
@ insert the corresponding map_script calls, text references, and movement table entries.
