#!/usr/bin/env python3
"""
Replace early Kanto identity strings with Asterra branding aligned to the
official Asterra Region pixel map (Aster Haven, Route 1, Eclipse Haven, …).
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build" / "pokefirered"

GLOBAL_SWAPS = [
    # Town / region signs — map labels
    ("data/maps/PalletTown/text.inc", "PALLET TOWN", "ASTER HAVEN"),
    ("data/maps/PalletTown/text.inc", "OAK POKéMON RESEARCH LAB", "LYRA POKéMON RESEARCH LAB"),
    ("data/maps/Route1/text.inc", "PALLET TOWN", "ASTER HAVEN"),
    # Next hub after Route 1 on the official map is Eclipse Haven (was Viridian)
    ("data/maps/Route1/text.inc", "VIRIDIAN CITY", "ECLIPSE HAVEN"),
    ("data/maps/ViridianCity/text.inc", "VIRIDIAN CITY", "ECLIPSE HAVEN"),
    ("data/maps/PalletTown_ProfessorOaksLab/text.inc", "PROF. OAK:", "PROF. LYRA:"),
    ("data/maps/PalletTown_ProfessorOaksLab/text.inc", "{RIVAL}:", "NOVA:"),
]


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

    for rel, old, new in GLOBAL_SWAPS:
        global_swap(rel, old, new)

    players_house = BUILD / "data/maps/PalletTown_PlayersHouse_1F/text.inc"
    if players_house.is_file():
        t = players_house.read_text(encoding="utf-8")
        t2 = t.replace("PROF. OAK", "PROF. LYRA").replace("Prof. Oak", "Prof. Lyra")
        if t2 != t:
            players_house.write_text(t2, encoding="utf-8")
            print("patched PlayersHouse_1F professor name")

    # Rival house sign
    pallet = BUILD / "data/maps/PalletTown/text.inc"
    if pallet.is_file():
        t = pallet.read_text(encoding="utf-8")
        t2 = t.replace("{RIVAL}'s house", "NOVA's house")
        if t2 != t:
            pallet.write_text(t2, encoding="utf-8")
            print("patched rival house sign")

    print("Asterra identity overlay applied (pixel-map labels).")


if __name__ == "__main__":
    main()
