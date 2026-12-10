#!/usr/bin/env python3
"""
Add Nova trainer parties and retarget the *walk-triggered* lab rival battle
(original RivalBattle* scripts) to use those parties + Nova dialogue.
Does NOT start a battle immediately after receiving a starter.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build" / "pokefirered"
OPPONENTS_FILE = BUILD / "include/constants/opponents.h"
PARTY_FILE = BUILD / "src/data/trainer_parties.h"
TRAINERS_FILE = BUILD / "src/data/trainers.h"
SCRIPTS_FILE = BUILD / "data/maps/PalletTown_ProfessorOaksLab/scripts.inc"
TEXT_FILE = BUILD / "data/maps/PalletTown_ProfessorOaksLab/text.inc"

PARTY_NAMES = {
    "SQUIRTLE": "sParty_AsterraNovaSquirtle",
    "BULBASAUR": "sParty_AsterraNovaBulbasaur",
    "CHARMANDER": "sParty_AsterraNovaCharmander",
    "TOTODILE": "sParty_AsterraNovaTotodile",
    "CHIKORITA": "sParty_AsterraNovaChikorita",
    "CYNDAQUIL": "sParty_AsterraNovaCyndaquil",
    "MUDKIP": "sParty_AsterraNovaMudkip",
    "TREECKO": "sParty_AsterraNovaTreecko",
    "TORCHIC": "sParty_AsterraNovaTorchic",
}

SPECIES = {
    "SQUIRTLE": "SPECIES_SQUIRTLE",
    "BULBASAUR": "SPECIES_BULBASAUR",
    "CHARMANDER": "SPECIES_CHARMANDER",
    "TOTODILE": "SPECIES_TOTODILE",
    "CHIKORITA": "SPECIES_CHIKORITA",
    "CYNDAQUIL": "SPECIES_CYNDAQUIL",
    "MUDKIP": "SPECIES_MUDKIP",
    "TREECKO": "SPECIES_TREECKO",
    "TORCHIC": "SPECIES_TORCHIC",
}

TRAINER_NAMES = {
    "SQUIRTLE": "TRAINER_ASTERRA_NOVA_SQUIRTLE",
    "BULBASAUR": "TRAINER_ASTERRA_NOVA_BULBASAUR",
    "CHARMANDER": "TRAINER_ASTERRA_NOVA_CHARMANDER",
    "TOTODILE": "TRAINER_ASTERRA_NOVA_TOTODILE",
    "CHIKORITA": "TRAINER_ASTERRA_NOVA_CHIKORITA",
    "CYNDAQUIL": "TRAINER_ASTERRA_NOVA_CYNDAQUIL",
    "MUDKIP": "TRAINER_ASTERRA_NOVA_MUDKIP",
    "TREECKO": "TRAINER_ASTERRA_NOVA_TREECKO",
    "TORCHIC": "TRAINER_ASTERRA_NOVA_TORCHIC",
}

GEN_VAR = "VAR_TEMP_5"

for required_file in (OPPONENTS_FILE, PARTY_FILE, TRAINERS_FILE, SCRIPTS_FILE, TEXT_FILE):
    if not required_file.is_file():
        raise SystemExit(f"Missing expected FireRed file: {required_file}")

opponents_text = OPPONENTS_FILE.read_text()
if "TRAINER_ASTERRA_NOVA_SQUIRTLE" not in opponents_text:
    marker = "#define NUM_TRAINERS                             743"
    additions = """#define TRAINER_ASTERRA_NOVA_SQUIRTLE           743
#define TRAINER_ASTERRA_NOVA_BULBASAUR          744
#define TRAINER_ASTERRA_NOVA_CHARMANDER         745
#define TRAINER_ASTERRA_NOVA_TOTODILE           746
#define TRAINER_ASTERRA_NOVA_CHIKORITA          747
#define TRAINER_ASTERRA_NOVA_CYNDAQUIL          748
#define TRAINER_ASTERRA_NOVA_MUDKIP             749
#define TRAINER_ASTERRA_NOVA_TREECKO            750
#define TRAINER_ASTERRA_NOVA_TORCHIC            751

#define NUM_TRAINERS                             752"""
    if marker not in opponents_text:
        raise SystemExit("Unexpected upstream opponents.h: NUM_TRAINERS marker not found")
    OPPONENTS_FILE.write_text(opponents_text.replace(marker, additions))

party_text = PARTY_FILE.read_text()
if "sParty_AsterraNovaSquirtle" not in party_text:
    marker = "// Start of actual trainer data"
    party_blocks = []
    for name, party_name in PARTY_NAMES.items():
        party_blocks.append(
            f"static const struct TrainerMonNoItemDefaultMoves {party_name}[] = {{\n"
            "    {\n"
            "        .iv = 0,\n"
            "        .lvl = 5,\n"
            f"        .species = {SPECIES[name]},\n"
            "    },\n"
            "};\n\n"
        )
    if marker not in party_text:
        raise SystemExit("Unexpected upstream trainer_parties.h: insertion marker not found")
    PARTY_FILE.write_text(
        party_text.replace(
            marker,
            "// Asterra: Nova's generation-aware level-5 counter parties.\n"
            + "".join(party_blocks)
            + marker,
        )
    )

trainer_text = TRAINERS_FILE.read_text()
if "TRAINER_ASTERRA_NOVA_SQUIRTLE" not in trainer_text:
    trainer_entries = []
    for name, party_name in PARTY_NAMES.items():
        trainer_entries.append(
            f"    [{TRAINER_NAMES[name]}] = {{\n"
            "        .trainerClass = TRAINER_CLASS_RIVAL_EARLY,\n"
            "        .encounterMusic_gender = TRAINER_ENCOUNTER_MUSIC_MALE,\n"
            "        .trainerPic = TRAINER_PIC_RIVAL_EARLY,\n"
            "        .trainerName = _(\"NOVA\"),\n"
            "        .items = {},\n"
            "        .doubleBattle = FALSE,\n"
            "        .aiFlags = AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT | AI_SCRIPT_CHECK_VIABILITY,\n"
            f"        .party = NO_ITEM_DEFAULT_MOVES({party_name}),\n"
            "    },\n"
        )
    trainer_array_end = trainer_text.rfind("\n};")
    if trainer_array_end < 0:
        raise SystemExit("Could not find gTrainers array terminator")
    TRAINERS_FILE.write_text(
        trainer_text[:trainer_array_end]
        + "\n"
        + "".join(trainer_entries)
        + trainer_text[trainer_array_end:]
    )

scripts = SCRIPTS_FILE.read_text(encoding="utf-8")

# Retarget the three original walk-triggered battle scripts to Nova trainers by gen.
# VAR_STARTER_MON: 0 grass -> rival fire; 1 water -> rival grass; 2 fire -> rival water
replacements = [
    (
        "PalletTown_ProfessorOaksLab_EventScript_RivalBattleCharmander::\n"
        "\ttrainerbattle_earlyrival TRAINER_RIVAL_OAKS_LAB_CHARMANDER, RIVAL_BATTLE_TUTORIAL, "
        "PalletTown_ProfessorOaksLab_Text_RivalDefeat, Text_RivalVictory\n"
        "\tgoto PalletTown_ProfessorOaksLab_EventScript_EndRivalBattle\n"
        "\tend\n",
        f"PalletTown_ProfessorOaksLab_EventScript_RivalBattleCharmander::\n"
        f"\tcall_if_eq {GEN_VAR}, 0, PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightCharmander\n"
        f"\tcall_if_eq {GEN_VAR}, 1, PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightCyndaquil\n"
        f"\tcall_if_eq {GEN_VAR}, 2, PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightTorchic\n"
        "\tgoto PalletTown_ProfessorOaksLab_EventScript_EndRivalBattle\n"
        "\tend\n",
    ),
    (
        "PalletTown_ProfessorOaksLab_EventScript_RivalBattleBulbasaur::\n"
        "\ttrainerbattle_earlyrival TRAINER_RIVAL_OAKS_LAB_BULBASAUR, RIVAL_BATTLE_TUTORIAL, "
        "PalletTown_ProfessorOaksLab_Text_RivalDefeat, Text_RivalVictory\n"
        "\tgoto PalletTown_ProfessorOaksLab_EventScript_EndRivalBattle\n"
        "\tend\n",
        f"PalletTown_ProfessorOaksLab_EventScript_RivalBattleBulbasaur::\n"
        f"\tcall_if_eq {GEN_VAR}, 0, PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightBulbasaur\n"
        f"\tcall_if_eq {GEN_VAR}, 1, PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightChikorita\n"
        f"\tcall_if_eq {GEN_VAR}, 2, PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightTreecko\n"
        "\tgoto PalletTown_ProfessorOaksLab_EventScript_EndRivalBattle\n"
        "\tend\n",
    ),
    (
        "PalletTown_ProfessorOaksLab_EventScript_RivalBattleSquirtle::\n"
        "\ttrainerbattle_earlyrival TRAINER_RIVAL_OAKS_LAB_SQUIRTLE, RIVAL_BATTLE_TUTORIAL, "
        "PalletTown_ProfessorOaksLab_Text_RivalDefeat, Text_RivalVictory\n"
        "\tgoto PalletTown_ProfessorOaksLab_EventScript_EndRivalBattle\n"
        "\tend\n",
        f"PalletTown_ProfessorOaksLab_EventScript_RivalBattleSquirtle::\n"
        f"\tcall_if_eq {GEN_VAR}, 0, PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightSquirtle\n"
        f"\tcall_if_eq {GEN_VAR}, 1, PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightTotodile\n"
        f"\tcall_if_eq {GEN_VAR}, 2, PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightMudkip\n"
        "\tgoto PalletTown_ProfessorOaksLab_EventScript_EndRivalBattle\n"
        "\tend\n",
    ),
]

for old, new in replacements:
    if old not in scripts:
        raise SystemExit("Could not find an original RivalBattle* script to retarget")
    scripts = scripts.replace(old, new, 1)

if "AsterraNovaFightCharmander" not in scripts:
    battle_helpers = """

PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightCharmander::
	trainerbattle_earlyrival TRAINER_ASTERRA_NOVA_CHARMANDER, RIVAL_BATTLE_TUTORIAL, PalletTown_ProfessorOaksLab_Text_AsterraNovaDefeat, Text_RivalVictory
	return
PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightCyndaquil::
	trainerbattle_earlyrival TRAINER_ASTERRA_NOVA_CYNDAQUIL, RIVAL_BATTLE_TUTORIAL, PalletTown_ProfessorOaksLab_Text_AsterraNovaDefeat, Text_RivalVictory
	return
PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightTorchic::
	trainerbattle_earlyrival TRAINER_ASTERRA_NOVA_TORCHIC, RIVAL_BATTLE_TUTORIAL, PalletTown_ProfessorOaksLab_Text_AsterraNovaDefeat, Text_RivalVictory
	return
PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightBulbasaur::
	trainerbattle_earlyrival TRAINER_ASTERRA_NOVA_BULBASAUR, RIVAL_BATTLE_TUTORIAL, PalletTown_ProfessorOaksLab_Text_AsterraNovaDefeat, Text_RivalVictory
	return
PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightChikorita::
	trainerbattle_earlyrival TRAINER_ASTERRA_NOVA_CHIKORITA, RIVAL_BATTLE_TUTORIAL, PalletTown_ProfessorOaksLab_Text_AsterraNovaDefeat, Text_RivalVictory
	return
PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightTreecko::
	trainerbattle_earlyrival TRAINER_ASTERRA_NOVA_TREECKO, RIVAL_BATTLE_TUTORIAL, PalletTown_ProfessorOaksLab_Text_AsterraNovaDefeat, Text_RivalVictory
	return
PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightSquirtle::
	trainerbattle_earlyrival TRAINER_ASTERRA_NOVA_SQUIRTLE, RIVAL_BATTLE_TUTORIAL, PalletTown_ProfessorOaksLab_Text_AsterraNovaDefeat, Text_RivalVictory
	return
PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightTotodile::
	trainerbattle_earlyrival TRAINER_ASTERRA_NOVA_TOTODILE, RIVAL_BATTLE_TUTORIAL, PalletTown_ProfessorOaksLab_Text_AsterraNovaDefeat, Text_RivalVictory
	return
PalletTown_ProfessorOaksLab_EventScript_AsterraNovaFightMudkip::
	trainerbattle_earlyrival TRAINER_ASTERRA_NOVA_MUDKIP, RIVAL_BATTLE_TUTORIAL, PalletTown_ProfessorOaksLab_Text_AsterraNovaDefeat, Text_RivalVictory
	return
"""
    scripts += battle_helpers

# Pre-battle dialogue: swap the original "Let's check out our Pokemon" line reference
# by rewriting the text labels below; keep the script call structure intact.
SCRIPTS_FILE.write_text(scripts, encoding="utf-8")

# Nova dialogue on existing text labels used by walk-trigger flow
text = TEXT_FILE.read_text(encoding="utf-8")

narrative_swaps = [
    (
        "PalletTown_ProfessorOaksLab_Text_RivalLetsCheckOutMons::",
        "PalletTown_ProfessorOaksLab_Text_RivalLetsCheckOutMons::\n"
        "    .string \"NOVA: Hold it, {PLAYER}.\\n\"\n"
        "    .string \"You felt it too, right? That pull from the Eclipse.\\p\"\n"
        "    .string \"Before we walk into it blind,\\n\"\n"
        "    .string \"let's see whose partner is ready.\"\n",
    ),
]

# Safer: replace full string bodies by locating label and next label
def replace_string_block(src: str, label: str, new_body_lines: list[str]) -> str:
    marker = label + "\n"
    if marker not in src:
        return src
    start = src.index(marker)
    # find next label-ish line starting with PalletTown_ or Text_
    rest = src[start + len(marker) :]
    end_rel = 0
    for i, line in enumerate(rest.splitlines(keepends=True)):
        if i == 0:
            end_rel += len(line)
            continue
        stripped = line.strip()
        if stripped.endswith("::") and not stripped.startswith("."):
            break
        end_rel += len(line)
    new_block = marker + "".join(new_body_lines)
    return src[:start] + new_block + src[start + len(marker) + end_rel :]

text = replace_string_block(
    text,
    "PalletTown_ProfessorOaksLab_Text_RivalLetsCheckOutMons",
    [
        "    .string \"NOVA: Hold it, {PLAYER}.\\n\"\n",
        "    .string \"You felt it too, right? That pull from the Eclipse.\\p\"\n",
        "    .string \"Before we walk into it blind,\\n\"\n",
        "    .string \"let's see whose partner is ready.\"\n",
    ],
)

text = replace_string_block(
    text,
    "PalletTown_ProfessorOaksLab_Text_RivalDefeat",
    [
        "    .string \"NOVA: …Tch.\\n\"\n",
        "    .string \"Fine. You earned that one.\\p\"\n",
        "    .string \"Don't get comfortable under the Eclipse.\"\n",
    ],
)

text = replace_string_block(
    text,
    "PalletTown_ProfessorOaksLab_Text_RivalIllTakeThisOneThen",
    [
        "    .string \"NOVA: Then I'll take this one.\\n\"\n",
        "    .string \"Type advantage is still advantage.\"\n",
    ],
)

if "PalletTown_ProfessorOaksLab_Text_AsterraNovaDefeat::" not in text:
    text += (
        "\nPalletTown_ProfessorOaksLab_Text_AsterraNovaDefeat::\n"
        "    .string \"NOVA: …Tch.\\n\"\n"
        "    .string \"Fine. You earned that one.\\p\"\n"
        "    .string \"Don't get comfortable under the Eclipse.\"\n"
    )

TEXT_FILE.write_text(text, encoding="utf-8")

print("Nova trainers wired to walk-triggered lab battle; immediate post-starter battle removed.")
