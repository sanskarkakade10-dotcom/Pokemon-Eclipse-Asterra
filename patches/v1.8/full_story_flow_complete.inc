@ // Asterra Complete Story Flow Scripts (v1.8)
@ // Ready for pret map script inclusion. Flags and trainers reference asterra_flags.json and trainer data.

Asterra_Opening_Lab::
	msgbox Asterra_Lyra_Intro, MSGBOX_DEFAULT
	call Asterra_StarterSelect
	setflag FLAG_RECEIVED_STARTER
	msgbox Asterra_Nova_RivalIntro, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_NOVA_1, Asterra_Nova_PreBattle, Asterra_Nova_PostBattle
	setflag FLAG_BEAT_NOVA_1
	warp MAP_ROUTE1_ASTERRA, 10, 10
	release
	end

Asterra_Route1_EclipseIncident::
	checkflag FLAG_ECLIPSE_INCIDENT_DONE
	goto_if_eq Asterra_Route1_Normal
	msgbox Asterra_Eclipse_Cutscene, MSGBOX_DEFAULT
	setflag FLAG_ECLIPSE_INCIDENT_DONE
	setflag FLAG_FIRST_ECLIPSE_INCIDENT
	release
	end

Asterra_Gym1_AsterHaven::
	trainerbattle_single TRAINER_GYM_LEADER_ASTER, Asterra_Gym1_Pre, Asterra_Gym1_Post
	setflag FLAG_BADGE01_GET
	setflag FLAG_BADGE_1
	msgbox Asterra_Badge1_Award, MSGBOX_DEFAULT
	release
	end

Asterra_Gym2_Lumina::
	trainerbattle_single TRAINER_GYM_LEADER_LUMINA, Asterra_Gym2_Pre, Asterra_Gym2_Post
	setflag FLAG_BADGE02_GET
	setflag FLAG_BADGE_2
	msgbox Asterra_Badge2_Award, MSGBOX_DEFAULT
	release
	end

Asterra_Gym3_Aether::
	trainerbattle_single TRAINER_GYM_LEADER_AETHER, Asterra_Gym3_Pre, Asterra_Gym3_Post
	setflag FLAG_BADGE03_GET
	setflag FLAG_BADGE_3
	msgbox Asterra_Badge3_Award, MSGBOX_DEFAULT
	release
	end

Asterra_Gym4_Nocturne::
	trainerbattle_single TRAINER_GYM_LEADER_NOCTURNE, Asterra_Gym4_Pre, Asterra_Gym4_Post
	setflag FLAG_BADGE04_GET
	setflag FLAG_BADGE_4
	msgbox Asterra_Badge4_Award, MSGBOX_DEFAULT
	release
	end

Asterra_Gym5_EclipseDepths::
	trainerbattle_single TRAINER_GYM_LEADER_ECLIPSE, Asterra_Gym5_Pre, Asterra_Gym5_Post
	setflag FLAG_BADGE05_GET
	setflag FLAG_BADGE_5
	msgbox Asterra_Badge5_Award, MSGBOX_DEFAULT
	release
	end

Asterra_Umbra_Midgame::
	msgbox Asterra_Umbra_Mid_Dialogue, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_UMBRA_MID, Asterra_Umbra_Mid_Pre, Asterra_Umbra_Mid_Post
	setflag FLAG_UMBRA_MID_DONE
	setflag FLAG_ARTIFACT_2
	release
	end

Asterra_Umbra_Late::
	msgbox Asterra_Umbra_Late_Dialogue, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_UMBRA_LATE, Asterra_Umbra_Late_Pre, Asterra_Umbra_Late_Post
	setflag FLAG_UMBRA_LATE_DONE
	setflag FLAG_ARTIFACT_3
	release
	end

Asterra_EliteFour_Aether::
	trainerbattle_single TRAINER_ELITE_AETHER, Asterra_E4_Aether_Pre, Asterra_E4_Aether_Post
	setflag FLAG_DEFEATED_AETHER_WEAVER
	release
	end

Asterra_EliteFour_Shadow::
	trainerbattle_single TRAINER_ELITE_SHADOW, Asterra_E4_Shadow_Pre, Asterra_E4_Shadow_Post
	setflag FLAG_DEFEATED_SHADOW_STALKER
	release
	end

Asterra_EliteFour_Veil::
	trainerbattle_single TRAINER_ELITE_VEIL, Asterra_E4_Veil_Pre, Asterra_E4_Veil_Post
	setflag FLAG_DEFEATED_VEIL_WALKER
	release
	end

Asterra_EliteFour_Core::
	trainerbattle_single TRAINER_ELITE_CORE, Asterra_E4_Core_Pre, Asterra_E4_Core_Post
	setflag FLAG_DEFEATED_CORE_GUARDIAN
	setflag FLAG_ELITE_FOUR_DEFEATED
	release
	end

Asterra_Champion_Solara::
	trainerbattle_single TRAINER_CHAMPION_SOLARA, Asterra_Champ_Pre, Asterra_Champ_Post
	setflag FLAG_BEAT_CHAMPION
	setflag FLAG_IS_CHAMPION
	msgbox Asterra_PostChamp_Transition, MSGBOX_DEFAULT
	warp MAP_BLACK_ECLIPSE_ZONE, 5, 5
	release
	end

Asterra_BlackEclipse_Final::
	msgbox Asterra_BlackEclipse_Ritual, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_ECLIPSE_SOVEREIGN, Asterra_Sovereign_Pre, Asterra_Sovereign_Post
	setflag FLAG_BLACK_ECLIPSE_AVERTED
	setflag FLAG_POSTGAME_UNLOCKED
	msgbox Asterra_Cycle_Resolved, MSGBOX_DEFAULT
	release
	end

Asterra_PostGame_Unlock::
	checkflag FLAG_BEAT_CHAMPION
	goto_if_eq Asterra_PostGame_Active
	release
	end

Asterra_Legendary_Celebi::
	msgbox Asterra_Celebi_Encounter, MSGBOX_DEFAULT
	wildbattle SPECIES_CELEBI, 30, ITEM_NONE
	setflag FLAG_CAUGHT_CELEBI
	release
	end

Asterra_Legendary_Rayquaza::
	msgbox Asterra_Rayquaza_Encounter, MSGBOX_DEFAULT
	wildbattle SPECIES_RAYQUAZA, 70, ITEM_NONE
	setflag FLAG_CAUGHT_RAYQUAZA
	release
	end

@ // Additional post-game and rematch hooks follow the same pattern
