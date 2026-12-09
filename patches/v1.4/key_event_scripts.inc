@ // Key Event Scripts for Asterra v1.4
@ // Stubs for major story events — ready for pret injection

Asterra_Opening_Lab::
	lockall
	faceplayer
	msgbox Asterra_Lyra_Intro, MSGBOX_DEFAULT
	closemessage
	@ Starter selection flow (see starter_system)
	releaseall
	end

Asterra_First_Gym::
	lockall
	msgbox Asterra_GymLeader_Pre, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_ASTER_HAVEN_GYM, Asterra_GymLeader_Lose, Asterra_GymLeader_Win
	msgbox Asterra_Badge_Award, MSGBOX_DEFAULT
	setflag FLAG_BADGE01_GET
	releaseall
	end

Asterra_Umbra_Confrontation_Mid::
	lockall
	msgbox Asterra_Umbra_Mid_Dialogue, MSGBOX_DEFAULT
	trainerbattle_double TRAINER_UMBRA_MID_GRUNTS, Asterra_Umbra_Lose, Asterra_Umbra_Win
	msgbox Asterra_Artifact_Fragment, MSGBOX_DEFAULT
	releaseall
	end

Asterra_Black_Eclipse_Endgame::
	lockall
	msgbox Asterra_Sovereign_Dialogue, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_ECLIPSE_SOVEREIGN, Asterra_Sovereign_Lose, Asterra_Sovereign_Win
	msgbox Asterra_Cycle_Interrupted, MSGBOX_DEFAULT
	setflag FLAG_CHAMPION_DEFEATED
	warp MAP_ECLIPSE_ARENA, 0, 0, 0
	releaseall
	end

@ Dialogue strings would be defined in corresponding string tables
