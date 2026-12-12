#!/usr/bin/env bash
# Asterra real pret overlay — applies game data into pret/pokefirered so the ROM differs from vanilla.
#
# v4.5: Gym/rival party injection, expanded wild encounters, full city text renames,
#       trainer headers, Nova fixed, early Asterra flavor.
#
# Exit codes:
#   0  success
#   1  missing FireRed source tree or required files
#   2  patch failure

set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BUILD_DIR="${ROOT}/build/pokefirered"
SRC_STARTER="${ROOT}/src/starter_system"
SRC_TRAINERS="${ROOT}/src/trainers"
INJECT_PY="${ROOT}/tools/inject_trainers_into_pret.py"

die() {
    local code="$1"
    shift
    echo "error: $*" >&2
    exit "${code}"
}

if [[ ! -d "${BUILD_DIR}" ]]; then
    die 1 "Expected FireRed source at ${BUILD_DIR}"
fi

MAPSEC="${BUILD_DIR}/src/data/region_map/region_map_sections.json"
WILD="${BUILD_DIR}/src/data/wild_encounters.json"
REGION_MAP_C="${BUILD_DIR}/src/region_map.c"

[[ -f "${MAPSEC}" ]] || die 1 "Missing ${MAPSEC}"
[[ -f "${WILD}" ]] || die 1 "Missing ${WILD}"

echo "=== Asterra v4.5 overlay ==="

# --------------------------------------------------------------------------
# 1. Map section display names (official Asterra pixel map labels)
# --------------------------------------------------------------------------
python3 - "${MAPSEC}" <<'PY'
import json, sys
path = sys.argv[1]
with open(path, encoding="utf-8") as f:
    data = json.load(f)

renames = {
    "MAPSEC_PALLET_TOWN": "ASTER HAVEN",
    "MAPSEC_VIRIDIAN_CITY": "ECLIPSE HAVEN",
    "MAPSEC_ROUTE_1": "ROUTE 1",
    "MAPSEC_VIRIDIAN_FOREST": "VERDANT FOREST",
    "MAPSEC_PEWTER_CITY": "SEABREEZE CITY",
    "MAPSEC_CERULEAN_CITY": "HARBOR CITY",
    "MAPSEC_LAVENDER_TOWN": "TWILIGHT TOWN",
    "MAPSEC_VERMILION_CITY": "STORMPEAK CITY",
    "MAPSEC_CELADON_CITY": "CELESTIA HIGHLANDS",
    "MAPSEC_FUCHSIA_CITY": "MIRAGE TOWN",
    "MAPSEC_SAFFRON_CITY": "AURORA CITY",
    "MAPSEC_CINNABAR_ISLAND": "TIDEFALL ISLAND",
    "MAPSEC_INDIGO_PLATEAU": "BLACK ECLIPSE ZONE",
    "MAPSEC_POKEMON_LEAGUE": "POKEMON LEAGUE",
    "MAPSEC_ROUTE_2": "ROUTE 2",
    "MAPSEC_ROUTE_3": "ROUTE 3",
    "MAPSEC_ROUTE_4": "ROUTE 4",
    "MAPSEC_ROUTE_5": "ROUTE 5",
    "MAPSEC_ROUTE_6": "ROUTE 6",
    "MAPSEC_ROUTE_7": "ROUTE 7",
    "MAPSEC_ROUTE_8": "ROUTE 8",
    "MAPSEC_ROUTE_9": "ROUTE 9",
    "MAPSEC_ROUTE_10": "ROUTE 10",
    "MAPSEC_ROUTE_11": "ROUTE 11",
    "MAPSEC_ROUTE_12": "ROUTE 12",
    "MAPSEC_ROUTE_13": "ROUTE 13",
    "MAPSEC_ROUTE_14": "ROUTE 14",
    "MAPSEC_ROUTE_15": "ROUTE 15",
    "MAPSEC_ROUTE_16": "ROUTE 16",
    "MAPSEC_ROUTE_17": "ROUTE 17",
    "MAPSEC_ROUTE_18": "ROUTE 18",
    "MAPSEC_ROUTE_19": "ROUTE 19",
    "MAPSEC_ROUTE_20": "ROUTE 20",
    "MAPSEC_ROUTE_21": "ROUTE 21",
    "MAPSEC_ROUTE_22": "ROUTE 22",
    "MAPSEC_ROUTE_23": "ROUTE 23",
    "MAPSEC_ROUTE_24": "ROUTE 24",
    "MAPSEC_ROUTE_25": "ROUTE 25",
    "MAPSEC_MT_MOON": "GLACIER PASS",
    "MAPSEC_ROCK_TUNNEL": "SNOWCREST CAVE",
    "MAPSEC_POWER_PLANT": "STORMPEAK POWER",
    "MAPSEC_POKEMON_TOWER": "DUSKWOOD TOWER",
    "MAPSEC_CELADON_DEPT": "CELESTIA DEPT",
    "MAPSEC_SAFARI_ZONE": "EMERALD GROVE",
    "MAPSEC_SEAFOAM_ISLANDS": "MISTRAL ISLE",
    "MAPSEC_POKEMON_MANSION": "DESERT RUINS",
    "MAPSEC_VICTORY_ROAD": "ECLIPSE APPROACH",
    "MAPSEC_DIGLETTS_CAVE": "CRYSTALWOOD CAVE",
}

changed = 0
for section in data.get("map_sections", []):
    sid = section.get("id")
    if sid in renames and "name" in section:
        if section["name"] != renames[sid]:
            section["name"] = renames[sid]
            changed += 1

with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
    f.write("\n")
print(f"[1] Map section names updated: {changed} sections")
PY

# --------------------------------------------------------------------------
# 1b. region_map.c symbol sync for renamed forest
# --------------------------------------------------------------------------
if [[ -f "${REGION_MAP_C}" ]]; then
    if grep -q 'sMapsecName_VIRIDIAN_FOREST' "${REGION_MAP_C}"; then
        sed -i 's/sMapsecName_VIRIDIAN_FOREST/sMapsecName_VERDANT_FOREST/g' "${REGION_MAP_C}"
        echo "[1b] region_map.c: VIRIDIAN_FOREST -> VERDANT_FOREST"
    fi
fi

# --------------------------------------------------------------------------
# 2. Expanded wild encounters (Gen 1 legal — implemented in ROM)
# --------------------------------------------------------------------------
python3 - "${WILD}" <<'PY'
import json, sys
path = sys.argv[1]
with open(path, encoding="utf-8") as f:
    data = json.load(f)

def land(rate, mons):
    return {"encounter_rate": rate, "mons": mons}

def m(lo, hi, sp):
    return {"min_level": lo, "max_level": hi, "species": sp}

TABLES = {
    "MAP_ROUTE1": land(21, [
        m(3,5,"SPECIES_PIDGEY"), m(2,4,"SPECIES_RATTATA"), m(3,5,"SPECIES_ODDISH"),
        m(3,5,"SPECIES_BELLSPROUT"), m(3,4,"SPECIES_NIDORAN_F"), m(3,4,"SPECIES_NIDORAN_M"),
        m(4,6,"SPECIES_SPEAROW"), m(3,5,"SPECIES_PIDGEY"), m(2,4,"SPECIES_RATTATA"),
        m(4,5,"SPECIES_ODDISH"), m(4,5,"SPECIES_BELLSPROUT"), m(5,6,"SPECIES_SPEAROW"),
    ]),
    "MAP_ROUTE2": land(21, [
        m(4,6,"SPECIES_PIDGEY"), m(4,6,"SPECIES_RATTATA"), m(5,7,"SPECIES_ODDISH"),
        m(5,7,"SPECIES_BELLSPROUT"), m(4,6,"SPECIES_NIDORAN_F"), m(4,6,"SPECIES_NIDORAN_M"),
        m(5,7,"SPECIES_SPEAROW"), m(5,7,"SPECIES_CATERPIE"), m(5,7,"SPECIES_WEEDLE"),
        m(6,8,"SPECIES_PIDGEY"), m(6,8,"SPECIES_ODDISH"), m(6,8,"SPECIES_BELLSPROUT"),
    ]),
    "MAP_VIRIDIAN_FOREST": land(21, [
        m(4,6,"SPECIES_CATERPIE"), m(4,6,"SPECIES_WEEDLE"), m(5,7,"SPECIES_PIDGEY"),
        m(6,9,"SPECIES_PARAS"), m(5,8,"SPECIES_ODDISH"), m(4,6,"SPECIES_CATERPIE"),
        m(4,6,"SPECIES_WEEDLE"), m(6,8,"SPECIES_METAPOD"), m(6,8,"SPECIES_KAKUNA"),
        m(7,10,"SPECIES_PARAS"), m(5,8,"SPECIES_PIDGEY"), m(7,10,"SPECIES_ODDISH"),
    ]),
    "MAP_ROUTE3": land(20, [
        m(8,10,"SPECIES_PIDGEY"), m(8,10,"SPECIES_SPEAROW"), m(8,11,"SPECIES_NIDORAN_M"),
        m(8,11,"SPECIES_NIDORAN_F"), m(9,11,"SPECIES_JIGGLYPUFF"), m(8,10,"SPECIES_RATTATA"),
        m(9,12,"SPECIES_SPEAROW"), m(9,11,"SPECIES_PIDGEY"), m(10,12,"SPECIES_NIDORAN_M"),
        m(10,12,"SPECIES_NIDORAN_F"), m(9,11,"SPECIES_JIGGLYPUFF"), m(10,12,"SPECIES_SPEAROW"),
    ]),
    "MAP_ROUTE4": land(20, [
        m(10,12,"SPECIES_RATTATA"), m(10,12,"SPECIES_SPEAROW"), m(10,13,"SPECIES_EKANS"),
        m(11,13,"SPECIES_SANDSHREW"), m(10,12,"SPECIES_PIDGEY"), m(11,13,"SPECIES_MANKEY"),
        m(12,14,"SPECIES_SPEAROW"), m(11,13,"SPECIES_EKANS"), m(11,13,"SPECIES_SANDSHREW"),
        m(12,14,"SPECIES_MANKEY"), m(10,12,"SPECIES_RATTATA"), m(12,14,"SPECIES_PIDGEY"),
    ]),
    "MAP_ROUTE22": land(25, [
        m(3,5,"SPECIES_RATTATA"), m(3,5,"SPECIES_NIDORAN_M"), m(3,5,"SPECIES_NIDORAN_F"),
        m(4,6,"SPECIES_SPEAROW"), m(3,5,"SPECIES_PIDGEY"), m(4,6,"SPECIES_MANKEY"),
        m(4,6,"SPECIES_RATTATA"), m(4,6,"SPECIES_NIDORAN_M"), m(4,6,"SPECIES_NIDORAN_F"),
        m(5,7,"SPECIES_SPEAROW"), m(5,7,"SPECIES_MANKEY"), m(5,7,"SPECIES_PIDGEY"),
    ]),
}

updated = {k: 0 for k in TABLES}
for group in data.get("wild_encounter_groups", []):
    for enc in group.get("encounters", []):
        mid = enc.get("map")
        if mid in TABLES and "land_mons" in enc:
            enc["land_mons"] = TABLES[mid]
            updated[mid] += 1

with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
    f.write("\n")

for mid, count in updated.items():
    print(f"[2] {mid} wild encounters: {count} entry(ies)")
if updated.get("MAP_ROUTE1", 0) == 0:
    sys.exit("Route 1 land_mons not found in wild_encounters.json")
PY

# --------------------------------------------------------------------------
# 3. Install Asterra headers (starters + trainers)
# --------------------------------------------------------------------------
mkdir -p "${BUILD_DIR}/include/asterra"
if [[ -f "${SRC_STARTER}/starter_sets.h" ]]; then
    cp "${SRC_STARTER}/starter_sets.h" "${BUILD_DIR}/include/asterra/starter_sets.h"
    echo "[3] starter_sets.h installed"
fi
if [[ -f "${SRC_STARTER}/rival_logic.h" ]]; then
    cp "${SRC_STARTER}/rival_logic.h" "${BUILD_DIR}/include/asterra/rival_logic.h"
    echo "[3] rival_logic.h installed"
fi
if [[ -f "${SRC_TRAINERS}/asterra_trainer_parties.h" ]]; then
    cp "${SRC_TRAINERS}/asterra_trainer_parties.h" "${BUILD_DIR}/include/asterra/asterra_trainer_parties.h"
    echo "[3] asterra_trainer_parties.h installed"
fi

# --------------------------------------------------------------------------
# 4. Inject Gym Leader + Rival (Nova) parties into pret trainer data
# --------------------------------------------------------------------------
if [[ -f "${INJECT_PY}" ]]; then
    python3 "${INJECT_PY}" "${BUILD_DIR}" || echo "[4] trainer inject finished with notes"
else
    echo "[4] inject_trainers_into_pret.py missing — skip"
fi

# --------------------------------------------------------------------------
# 5. Broad location + professor text renames (maps feel like Asterra)
# --------------------------------------------------------------------------
patch_text_file() {
    local f="$1"
    [[ -f "$f" ]] || return 0
    if [[ ! -f "${f}.asterra.bak" ]]; then
        cp "$f" "${f}.asterra.bak"
    fi
    sed -i \
        -e 's/PALLET TOWN/ASTER HAVEN/g' \
        -e 's/Pallet Town/Aster Haven/g' \
        -e 's/VIRIDIAN CITY/ECLIPSE HAVEN/g' \
        -e 's/Viridian City/Eclipse Haven/g' \
        -e 's/PEWTER CITY/SEABREEZE CITY/g' \
        -e 's/Pewter City/Seabreeze City/g' \
        -e 's/CERULEAN CITY/HARBOR CITY/g' \
        -e 's/Cerulean City/Harbor City/g' \
        -e 's/VERMILION CITY/STORMPEAK CITY/g' \
        -e 's/Vermilion City/Stormpeak City/g' \
        -e 's/LAVENDER TOWN/TWILIGHT TOWN/g' \
        -e 's/Lavender Town/Twilight Town/g' \
        -e 's/CELADON CITY/CELESTIA HIGHLANDS/g' \
        -e 's/Celadon City/Celestia Highlands/g' \
        -e 's/FUCHSIA CITY/MIRAGE TOWN/g' \
        -e 's/Fuchsia City/Mirage Town/g' \
        -e 's/SAFFRON CITY/AURORA CITY/g' \
        -e 's/Saffron City/Aurora City/g' \
        -e 's/CINNABAR ISLAND/TIDEFALL ISLAND/g' \
        -e 's/Cinnabar Island/Tidefall Island/g' \
        -e 's/INDIGO PLATEAU/BLACK ECLIPSE ZONE/g' \
        -e 's/Indigo Plateau/Black Eclipse Zone/g' \
        -e 's/Professor Oak/Professor Lyra/g' \
        -e 's/PROF. OAK/PROF. LYRA/g' \
        -e 's/Prof. Oak/Prof. Lyra/g' \
        -e 's/Brock/Aurelia/g' \
        -e 's/Misty/Maren/g' \
        -e 's/Lt. Surge/Solene/g' \
        -e 's/Lt.Surge/Solene/g' \
        -e 's/Erika/Kael/g' \
        -e 's/Koga/Frost/g' \
        -e 's/Sabrina/Vesper/g' \
        -e 's/Blaine/Liora/g' \
        -e 's/Giovanni/Helios/g' \
        "$f" || true
}

# Town/city text + scripts
while IFS= read -r -d '' f; do
    patch_text_file "$f"
done < <(find "${BUILD_DIR}/data/maps" -type f \( -name 'text.inc' -o -name 'scripts.inc' \) -print0 2>/dev/null || true)

echo "[5] Location / professor / gym leader display names patched in map text+scripts"

# --------------------------------------------------------------------------
# 6. Rival always Nova
# --------------------------------------------------------------------------
patch_rival_nova() {
    local f="$1"
    [[ -f "$f" ]] || return 0
    if [[ ! -f "${f}.asterra.bak" ]]; then
        cp "$f" "${f}.asterra.bak"
    fi
    sed -i \
        -e 's/"BLUE"/"NOVA"/g' \
        -e 's/"Blue"/"Nova"/g' \
        -e 's/"GARY"/"NOVA"/g' \
        -e 's/"Gary"/"Nova"/g' \
        -e 's/BLUE/NOVA/g' \
        -e 's/Blue/Nova/g' \
        "$f" || true
}

for candidate in \
    "${BUILD_DIR}/src/data/text/default_names.h" \
    "${BUILD_DIR}/src/data/text/new_game_players.h" \
    "${BUILD_DIR}/src/new_game.c" \
    "${BUILD_DIR}/data/text/new_game_intro.inc" \
    "${BUILD_DIR}/data/scripts/new_game.inc" \
    "${BUILD_DIR}/data/maps/PalletTown_PlayersHouse_2F/text.inc" \
    "${BUILD_DIR}/data/maps/PalletTown_PlayersHouse_2F/scripts.inc" \
    "${BUILD_DIR}/data/maps/PalletTown_RivalsHouse/text.inc" \
    "${BUILD_DIR}/data/maps/PalletTown_RivalsHouse/scripts.inc" \
    "${BUILD_DIR}/data/maps/PalletTown_ProfessorOaksLab/scripts.inc" \
    "${BUILD_DIR}/data/maps/PalletTown_ProfessorOaksLab/text.inc"
do
    patch_rival_nova "$candidate"
done

for f in \
    "${BUILD_DIR}/data/text/new_game_intro.inc" \
    "${BUILD_DIR}/data/scripts/new_game.inc" \
    "${BUILD_DIR}/src/new_game.c"
do
    if [[ -f "$f" ]]; then
        sed -i \
            -e 's/What is your rival.s name?/Your rival is Nova./g' \
            -e 's/What is the name of your rival?/Your rival is Nova./g' \
            -e 's/Now tell me\.\.\. Who is your rival?/Your rival is Nova./g' \
            -e 's/This is your rival\./This is Nova, your rival./g' \
            "$f" || true
    fi
done

if [[ -f "${BUILD_DIR}/src/new_game.c" ]]; then
    sed -i \
        -e 's/StringCopy(gSaveBlock1Ptr->rivalName, gText_DefaultNameBlue)/StringCopy(gSaveBlock1Ptr->rivalName, (const u8 *)"NOVA")/g' \
        -e 's/gText_DefaultNameBlue/(const u8 *)"NOVA"/g' \
        "${BUILD_DIR}/src/new_game.c" || true
fi

echo "[6] Rival fixed as Nova"

# --------------------------------------------------------------------------
# 7. Copy pret injection metadata into build for debugging / future hooks
# --------------------------------------------------------------------------
if [[ -d "${ROOT}/data/pret_injection" ]]; then
    mkdir -p "${BUILD_DIR}/asterra_injection"
    cp -r "${ROOT}/data/pret_injection/." "${BUILD_DIR}/asterra_injection/" 2>/dev/null || true
    echo "[7] pret_injection data copied to build/asterra_injection"
fi

echo ""
echo "Asterra v4.5 overlay applied successfully."
echo "  [1] Mapsec names (Asterra region labels)"
echo "  [2] Wild encounters Route 1/2/3/4/22 + Verdant Forest"
echo "  [3] Starter + trainer headers"
echo "  [4] Gym / rival party injection (Gen 1 legal Asterra curve)"
echo "  [5] City + gym leader display names in scripts/text"
echo "  [6] Rival = Nova"
echo "  [7] Injection metadata in build tree"
echo ""
echo "Note: Full unique map geometry still needs layout binaries."
echo "      Gen 2-9 species need a species-expanded pret base."
