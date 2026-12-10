#!/usr/bin/env python3
"""
Replace early Kanto identity strings with Asterra branding so a stock
FireRed base starts to feel like the new region without full map redesign.

Targets: town signs, lab flavor, rival name display, route intro text.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build" / "pokefirered"

REPLACEMENTS = [
    # Town / region signs
    ("data/maps/PalletTown/text.inc",
     'PalletTown_Text_TownSign::\n    .string "PALLET TOWN\\n"\n    .string "Shades of your journey await!$"',
     'PalletTown_Text_TownSign::\n    .string "ASTER HAVEN\\n"\n    .string "Where the Eclipse Cycle begins!$"'),
    ("data/maps/PalletTown/text.inc",
     'PalletTown_Text_OakPokemonResearchLab::\n    .string "OAK POKéMON RESEARCH LAB$"',
     'PalletTown_Text_OakPokemonResearchLab::\n    .string "LYRA POKéMON RESEARCH LAB$"'),
    ("data/maps/PalletTown/text.inc",
     'PalletTown_Text_PlayersHouse::\n    .string "{PLAYER}\'s house$"',
     'PalletTown_Text_PlayersHouse::\n    .string "{PLAYER}\'s house\\n"\n    .string "Aster Haven$"'),
    ("data/maps/PalletTown/text.inc",
     'PalletTown_Text_RivalsHouse::\n    .string "{RIVAL}\'s house$"',
     'PalletTown_Text_RivalsHouse::\n    .string "NOVA\'s house$"'),

    # Route 1 sign / flavor if present
    ("data/maps/Route1/text.inc",
     'Route1_Text_RouteSign::\n    .string "ROUTE 1\\n"\n    .string "PALLET TOWN - VIRIDIAN CITY$"',
     'Route1_Text_RouteSign::\n    .string "ROUTE 1\\n"\n    .string "ASTER HAVEN - LUMINA PATH$"'),
]

# Broader safe string swaps applied file-wide when exact blocks differ across revisions
GLOBAL_SWAPS = [
    ("data/maps/PalletTown/text.inc", "PALLET TOWN", "ASTER HAVEN"),
    ("data/maps/PalletTown/text.inc", "OAK POKéMON RESEARCH LAB", "LYRA POKéMON RESEARCH LAB"),
    ("data/maps/Route1/text.inc", "PALLET TOWN", "ASTER HAVEN"),
    ("data/maps/Route1/text.inc", "VIRIDIAN CITY", "LUMINA REST"),
    ("data/maps/ViridianCity/text.inc", "VIRIDIAN CITY", "LUMINA REST"),
    ("data/maps/PalletTown_ProfessorOaksLab/text.inc", "PROF. OAK:", "PROF. LYRA:"),
    ("data/maps/PalletTown_ProfessorOaksLab/text.inc", "{RIVAL}:", "NOVA:"),
]


def patch_file(rel_path: str, old: str, new: str) -> bool:
    path = BUILD / rel_path
    if not path.is_file():
        print(f"skip missing {rel_path}")
        return False
    text = path.read_text(encoding="utf-8")
    if old not in text:
        return False
    path.write_text(text.replace(old, new), encoding="utf-8")
    print(f"patched exact block in {rel_path}")
    return True


def global_swap(rel_path: str, old: str, new: str) -> bool:
    path = BUILD / rel_path
    if not path.is_file():
        print(f"skip missing {rel_path}")
        return False
    text = path.read_text(encoding="utf-8")
    if old not in text:
        return False
    path.write_text(text.replace(old, new), encoding="utf-8")
    print(f"swapped '{old}' -> '{new}' in {rel_path}")
    return True


def main() -> None:
    if not BUILD.is_dir():
        raise SystemExit(f"Build tree not found: {BUILD}")

    for rel, old, new in REPLACEMENTS:
        patch_file(rel, old, new)

    for rel, old, new in GLOBAL_SWAPS:
        global_swap(rel, old, new)

    # Title / intro: soften remaining PALLET references in early mom/oak lines
    players_house = BUILD / "data/maps/PalletTown_PlayersHouse_1F/text.inc"
    if players_house.is_file():
        t = players_house.read_text(encoding="utf-8")
        t2 = t.replace("PROF. OAK", "PROF. LYRA").replace("Prof. Oak", "Prof. Lyra")
        if t2 != t:
            players_house.write_text(t2, encoding="utf-8")
            print("patched PlayersHouse_1F professor name")

    print("Asterra identity overlay applied.")


if __name__ == "__main__":
    main()
