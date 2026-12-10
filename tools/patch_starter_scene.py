#!/usr/bin/env python3
"""
Restore original Poké Ball starter selection while adding Asterra flavor:
- Generation choice once during the lab intro (stored in VAR_TEMP_5)
- Player still walks up and picks a ball (grass / water / fire slot)
- Species inside the ball depend on chosen generation
- No immediate rival battle; original walk triggers still fire later
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build" / "pokefirered"
SCRIPTS = BUILD / "data/maps/PalletTown_ProfessorOaksLab/scripts.inc"
TEXT = BUILD / "data/maps/PalletTown_ProfessorOaksLab/text.inc"

# VAR_TEMP_5 holds Asterra generation: 0=GenI, 1=GenII, 2=GenIII
GEN_VAR = "VAR_TEMP_5"


def replace_once(text: str, old: str, new: str, label: str) -> str:
    if old not in text:
        raise SystemExit(f"Could not find block for {label}")
    return text.replace(old, new, 1)


def main() -> None:
    if not SCRIPTS.is_file() or not TEXT.is_file():
        raise SystemExit("Lab scripts/text missing in build tree")

    scripts = SCRIPTS.read_text(encoding="utf-8")
    text = TEXT.read_text(encoding="utf-8")

    # --- 1) Intro scene: Asterra + Nova dialogue + generation pick, then free movement ---
    old_scene = """PalletTown_ProfessorOaksLab_ChooseStarterScene::
	lockall
	textcolor NPC_TEXT_COLOR_MALE
	applymovement LOCALID_OAKS_LAB_PROF_OAK, PalletTown_ProfessorOaksLab_Movement_OakEnter
	waitmovement 0
	removeobject LOCALID_OAKS_LAB_PROF_OAK
	setobjectxyperm LOCALID_OAKS_LAB_PROF_OAK, 6, 3
	setobjectmovementtype LOCALID_OAKS_LAB_PROF_OAK, MOVEMENT_TYPE_FACE_DOWN
	clearflag FLAG_HIDE_OAK_IN_HIS_LAB
	applymovement LOCALID_PLAYER, PalletTown_ProfessorOaksLab_Movement_PlayerEnter
	waitmovement 0
	applymovement LOCALID_OAKS_LAB_RIVAL, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	clearflag FLAG_DONT_TRANSITION_MUSIC
	savebgm MUS_DUMMY
	fadedefaultbgm
	msgbox PalletTown_ProfessorOaksLab_Text_RivalFedUpWithWaiting
	closemessage
	delay 60
	msgbox PalletTown_ProfessorOaksLab_Text_OakThreeMonsChooseOne
	closemessage
	delay 30
	applymovement LOCALID_OAKS_LAB_RIVAL, PalletTown_ProfessorOaksLab_Movement_RivalReact
	waitmovement 0
	msgbox PalletTown_ProfessorOaksLab_Text_RivalNoFairWhatAboutMe
	msgbox PalletTown_ProfessorOaksLab_Text_OakBePatientRival
	setvar VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB, 2
	releaseall
	end
"""

    new_scene = f"""PalletTown_ProfessorOaksLab_ChooseStarterScene::
	lockall
	textcolor NPC_TEXT_COLOR_MALE
	applymovement LOCALID_OAKS_LAB_PROF_OAK, PalletTown_ProfessorOaksLab_Movement_OakEnter
	waitmovement 0
	removeobject LOCALID_OAKS_LAB_PROF_OAK
	setobjectxyperm LOCALID_OAKS_LAB_PROF_OAK, 6, 3
	setobjectmovementtype LOCALID_OAKS_LAB_PROF_OAK, MOVEMENT_TYPE_FACE_DOWN
	clearflag FLAG_HIDE_OAK_IN_HIS_LAB
	applymovement LOCALID_PLAYER, PalletTown_ProfessorOaksLab_Movement_PlayerEnter
	waitmovement 0
	applymovement LOCALID_OAKS_LAB_RIVAL, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	clearflag FLAG_DONT_TRANSITION_MUSIC
	savebgm MUS_DUMMY
	fadedefaultbgm
	msgbox PalletTown_ProfessorOaksLab_Text_AsterraNovaFedUp
	closemessage
	delay 40
	msgbox PalletTown_ProfessorOaksLab_Text_AsterraLyraThreeGens
	closemessage
	delay 20
	msgbox PalletTown_ProfessorOaksLab_Text_AsterraChooseGenerationI, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PalletTown_ProfessorOaksLab_EventScript_AsterraSetGenI
	msgbox PalletTown_ProfessorOaksLab_Text_AsterraChooseGenerationII, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PalletTown_ProfessorOaksLab_EventScript_AsterraSetGenII
	msgbox PalletTown_ProfessorOaksLab_Text_AsterraChooseGenerationIII, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PalletTown_ProfessorOaksLab_EventScript_AsterraSetGenIII
	@ default Gen I if player declines all
	setvar {GEN_VAR}, 0
	goto PalletTown_ProfessorOaksLab_EventScript_AsterraAfterGenPick
	end

PalletTown_ProfessorOaksLab_EventScript_AsterraSetGenI::
	setvar {GEN_VAR}, 0
	goto PalletTown_ProfessorOaksLab_EventScript_AsterraAfterGenPick
	end

PalletTown_ProfessorOaksLab_EventScript_AsterraSetGenII::
	setvar {GEN_VAR}, 1
	goto PalletTown_ProfessorOaksLab_EventScript_AsterraAfterGenPick
	end

PalletTown_ProfessorOaksLab_EventScript_AsterraSetGenIII::
	setvar {GEN_VAR}, 2
	goto PalletTown_ProfessorOaksLab_EventScript_AsterraAfterGenPick
	end

PalletTown_ProfessorOaksLab_EventScript_AsterraAfterGenPick::
	msgbox PalletTown_ProfessorOaksLab_Text_AsterraLyraPickABall
	closemessage
	delay 20
	applymovement LOCALID_OAKS_LAB_RIVAL, PalletTown_ProfessorOaksLab_Movement_RivalReact
	waitmovement 0
	msgbox PalletTown_ProfessorOaksLab_Text_AsterraNovaImpatient
	msgbox PalletTown_ProfessorOaksLab_Text_AsterraLyraPatience
	setvar VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB, 2
	releaseall
	end
"""

    scripts = replace_once(scripts, old_scene, new_scene, "ChooseStarterScene")

    # --- 2) Ball scripts: species depend on generation ---
    old_bulba = """PalletTown_ProfessorOaksLab_EventScript_BulbasaurBall::
	lock
	faceplayer
	setvar PLAYER_STARTER_NUM, 0
	setvar PLAYER_STARTER_SPECIES, SPECIES_BULBASAUR
	setvar RIVAL_STARTER_SPECIES, SPECIES_CHARMANDER
	setvar RIVAL_STARTER_ID, LOCALID_CHARMANDER_BALL
	goto_if_ge VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB, 3, PalletTown_ProfessorOaksLab_EventScript_LastPokeBall
	goto_if_eq VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB, 2, PalletTown_ProfessorOaksLab_EventScript_ConfirmStarterChoice
	msgbox PalletTown_ProfessorOaksLab_Text_ThoseArePokeBalls
	release
	end
"""

    new_bulba = f"""PalletTown_ProfessorOaksLab_EventScript_BulbasaurBall::
	lock
	faceplayer
	setvar PLAYER_STARTER_NUM, 0
	@ Grass slot: Bulbasaur / Chikorita / Treecko by generation
	call_if_eq {GEN_VAR}, 0, PalletTown_ProfessorOaksLab_EventScript_AsterraGrassGenI
	call_if_eq {GEN_VAR}, 1, PalletTown_ProfessorOaksLab_EventScript_AsterraGrassGenII
	call_if_eq {GEN_VAR}, 2, PalletTown_ProfessorOaksLab_EventScript_AsterraGrassGenIII
	setvar RIVAL_STARTER_ID, LOCALID_CHARMANDER_BALL
	goto_if_ge VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB, 3, PalletTown_ProfessorOaksLab_EventScript_LastPokeBall
	goto_if_eq VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB, 2, PalletTown_ProfessorOaksLab_EventScript_ConfirmStarterChoice
	msgbox PalletTown_ProfessorOaksLab_Text_ThoseArePokeBalls
	release
	end

PalletTown_ProfessorOaksLab_EventScript_AsterraGrassGenI::
	setvar PLAYER_STARTER_SPECIES, SPECIES_BULBASAUR
	setvar RIVAL_STARTER_SPECIES, SPECIES_CHARMANDER
	return

PalletTown_ProfessorOaksLab_EventScript_AsterraGrassGenII::
	setvar PLAYER_STARTER_SPECIES, SPECIES_CHIKORITA
	setvar RIVAL_STARTER_SPECIES, SPECIES_CYNDAQUIL
	return

PalletTown_ProfessorOaksLab_EventScript_AsterraGrassGenIII::
	setvar PLAYER_STARTER_SPECIES, SPECIES_TREECKO
	setvar RIVAL_STARTER_SPECIES, SPECIES_TORCHIC
	return
"""

    scripts = replace_once(scripts, old_bulba, new_bulba, "BulbasaurBall")

    old_squirt = """PalletTown_ProfessorOaksLab_EventScript_SquirtleBall::
	lock
	faceplayer
	setvar PLAYER_STARTER_NUM, 1
	setvar PLAYER_STARTER_SPECIES, SPECIES_SQUIRTLE
	setvar RIVAL_STARTER_SPECIES, SPECIES_BULBASAUR
	setvar RIVAL_STARTER_ID, LOCALID_BULBASAUR_BALL
	goto_if_ge VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB, 3, PalletTown_ProfessorOaksLab_EventScript_LastPokeBall
	goto_if_eq VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB, 2, PalletTown_ProfessorOaksLab_EventScript_ConfirmStarterChoice
	msgbox PalletTown_ProfessorOaksLab_Text_ThoseArePokeBalls
	release
	end
"""

    new_squirt = f"""PalletTown_ProfessorOaksLab_EventScript_SquirtleBall::
	lock
	faceplayer
	setvar PLAYER_STARTER_NUM, 1
	@ Water slot: Squirtle / Totodile / Mudkip by generation
	call_if_eq {GEN_VAR}, 0, PalletTown_ProfessorOaksLab_EventScript_AsterraWaterGenI
	call_if_eq {GEN_VAR}, 1, PalletTown_ProfessorOaksLab_EventScript_AsterraWaterGenII
	call_if_eq {GEN_VAR}, 2, PalletTown_ProfessorOaksLab_EventScript_AsterraWaterGenIII
	setvar RIVAL_STARTER_ID, LOCALID_BULBASAUR_BALL
	goto_if_ge VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB, 3, PalletTown_ProfessorOaksLab_EventScript_LastPokeBall
	goto_if_eq VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB, 2, PalletTown_ProfessorOaksLab_EventScript_ConfirmStarterChoice
	msgbox PalletTown_ProfessorOaksLab_Text_ThoseArePokeBalls
	release
	end

PalletTown_ProfessorOaksLab_EventScript_AsterraWaterGenI::
	setvar PLAYER_STARTER_SPECIES, SPECIES_SQUIRTLE
	setvar RIVAL_STARTER_SPECIES, SPECIES_BULBASAUR
	return

PalletTown_ProfessorOaksLab_EventScript_AsterraWaterGenII::
	setvar PLAYER_STARTER_SPECIES, SPECIES_TOTODILE
	setvar RIVAL_STARTER_SPECIES, SPECIES_CHIKORITA
	return

PalletTown_ProfessorOaksLab_EventScript_AsterraWaterGenIII::
	setvar PLAYER_STARTER_SPECIES, SPECIES_MUDKIP
	setvar RIVAL_STARTER_SPECIES, SPECIES_TREECKO
	return
"""

    scripts = replace_once(scripts, old_squirt, new_squirt, "SquirtleBall")

    old_charm = """PalletTown_ProfessorOaksLab_EventScript_CharmanderBall::
	lock
	faceplayer
	setvar PLAYER_STARTER_NUM, 2
	setvar PLAYER_STARTER_SPECIES, SPECIES_CHARMANDER
	setvar RIVAL_STARTER_SPECIES, SPECIES_SQUIRTLE
	setvar RIVAL_STARTER_ID, LOCALID_SQUIRTLE_BALL
	goto_if_ge VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB, 3, PalletTown_ProfessorOaksLab_EventScript_LastPokeBall
	goto_if_eq VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB, 2, PalletTown_ProfessorOaksLab_EventScript_ConfirmStarterChoice
	msgbox PalletTown_ProfessorOaksLab_Text_ThoseArePokeBalls
	release
	end
"""

    new_charm = f"""PalletTown_ProfessorOaksLab_EventScript_CharmanderBall::
	lock
	faceplayer
	setvar PLAYER_STARTER_NUM, 2
	@ Fire slot: Charmander / Cyndaquil / Torchic by generation
	call_if_eq {GEN_VAR}, 0, PalletTown_ProfessorOaksLab_EventScript_AsterraFireGenI
	call_if_eq {GEN_VAR}, 1, PalletTown_ProfessorOaksLab_EventScript_AsterraFireGenII
	call_if_eq {GEN_VAR}, 2, PalletTown_ProfessorOaksLab_EventScript_AsterraFireGenIII
	setvar RIVAL_STARTER_ID, LOCALID_SQUIRTLE_BALL
	goto_if_ge VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB, 3, PalletTown_ProfessorOaksLab_EventScript_LastPokeBall
	goto_if_eq VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB, 2, PalletTown_ProfessorOaksLab_EventScript_ConfirmStarterChoice
	msgbox PalletTown_ProfessorOaksLab_Text_ThoseArePokeBalls
	release
	end

PalletTown_ProfessorOaksLab_EventScript_AsterraFireGenI::
	setvar PLAYER_STARTER_SPECIES, SPECIES_CHARMANDER
	setvar RIVAL_STARTER_SPECIES, SPECIES_SQUIRTLE
	return

PalletTown_ProfessorOaksLab_EventScript_AsterraFireGenII::
	setvar PLAYER_STARTER_SPECIES, SPECIES_CYNDAQUIL
	setvar RIVAL_STARTER_SPECIES, SPECIES_TOTODILE
	return

PalletTown_ProfessorOaksLab_EventScript_AsterraFireGenIII::
	setvar PLAYER_STARTER_SPECIES, SPECIES_TORCHIC
	setvar RIVAL_STARTER_SPECIES, SPECIES_MUDKIP
	return
"""

    scripts = replace_once(scripts, old_charm, new_charm, "CharmanderBall")

    SCRIPTS.write_text(scripts, encoding="utf-8")

    # --- 3) Nova / Lyra text ---
    text_add = r'''

PalletTown_ProfessorOaksLab_Text_AsterraNovaFedUp::
    .string "NOVA: Finally.\n"
    .string "I was starting to think the Eclipse\l"
    .string "had frozen time in this lab.$"

PalletTown_ProfessorOaksLab_Text_AsterraLyraThreeGens::
    .string "PROF. LYRA: Patience, Nova.\p"
    .string "{PLAYER}, welcome to ASTERRA.\n"
    .string "I prepared partners from three eras.\p"
    .string "First, choose a generation.\n"
    .string "Then take the POKé BALL that calls to you.$"

PalletTown_ProfessorOaksLab_Text_AsterraChooseGenerationI::
    .string "Choose GENERATION I partners?\n"
    .string "(BULBASAUR, CHARMANDER, SQUIRTLE)$"

PalletTown_ProfessorOaksLab_Text_AsterraChooseGenerationII::
    .string "Choose GENERATION II partners?\n"
    .string "(CHIKORITA, CYNDAQUIL, TOTODILE)$"

PalletTown_ProfessorOaksLab_Text_AsterraChooseGenerationIII::
    .string "Choose GENERATION III partners?\n"
    .string "(TREECKO, TORCHIC, MUDKIP)$"

PalletTown_ProfessorOaksLab_Text_AsterraLyraPickABall::
    .string "PROF. LYRA: Good.\n"
    .string "Walk to a POKé BALL on the table and\l"
    .string "choose the partner inside.$"

PalletTown_ProfessorOaksLab_Text_AsterraNovaImpatient::
    .string "NOVA: Three eras, one choice.\n"
    .string "Don't overthink it, {PLAYER}.\p"
    .string "Whoever hesitates under the Eclipse\n"
    .string "gets left behind.$"

PalletTown_ProfessorOaksLab_Text_AsterraLyraPatience::
    .string "PROF. LYRA: Nova.\n"
    .string "Let {PLAYER} decide without pressure.\p"
    .string "There will be time for rivalry\n"
    .string "once both of you have partners.$"
'''

    if "PalletTown_ProfessorOaksLab_Text_AsterraNovaFedUp::" not in text:
        TEXT.write_text(text + text_add, encoding="utf-8")

    print("Asterra Poké Ball starter flow + generation pick applied.")


if __name__ == "__main__":
    main()
