@ // Expanded Key Event Scripts for Asterra v1.5
@ // More complete pret-style stubs with flags, warps, and multi-event flow

Asterra_Opening_Lab::
	lockall
	faceplayer
	msgbox Asterra_Lyra_Intro, MSGBOX_DEFAULT
	closemessage
	@ Multi-gen starter selection (integrate with starter_system)
	setflag FLAG_STARTER_CHOSEN
	releaseall
	end

Asterra_Route1_Entry::
	lockall
	msgbox Asterra_Route1_Flavor, MSGBOX_DEFAULT
	closemessage
	@ Wild encounters from data/encounters/route1_asterra.json
	releaseall
	end

Asterra_First_Gym::
	lockall
	msgbox Asterra_GymLeader_Pre, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_ASTER_HAVEN_GYM, Asterra_GymLeader_Lose, Asterra_GymLeader_Win
	msgbox Asterra_Badge_Award, MSGBOX_DEFAULT
	setflag FLAG_BADGE01_GET
	@ Warp to next route
	warp MAP_ROUTE2, 0, 0, 0
	releaseall
	end

Asterra_Umbra_Confrontation_Mid::
	lockall
	msgbox Asterra_Umbra_Mid_Dialogue, MSGBOX_DEFAULT
	trainerbattle_double TRAINER_UMBRA_MID_GRUNTS, Asterra_Umbra_Lose, Asterra_Umbra_Win
	msgbox Asterra_Artifact_Fragment, MSGBOX_DEFAULT
	setflag FLAG_ARTIFACT_FRAGMENT_2
	releaseall
	end

Asterra_Black_Eclipse_Endgame::
	lockall
	msgbox Asterra_Sovereign_Dialogue, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_ECLIPSE_SOVEREIGN, Asterra_Sovereign_Lose, Asterra_Sovereign_Win
	msgbox Asterra_Cycle_Interrupted, MSGBOX_DEFAULT
	setflag FLAG_CHAMPION_DEFEATED
	setflag FLAG_POSTGAME_UNLOCKED
	warp MAP_ECLIPSE_ARENA, 0, 0, 0
	releaseall
	end

Asterra_Postgame_Legendary_Trigger::
	lockall
	msgbox Asterra_Legendary_Approach, MSGBOX_DEFAULT
	@ Legendary encounter from postgame_legendaries.json
	releaseall
	end

@ Dialogue strings defined in string tables (expand as needed)
