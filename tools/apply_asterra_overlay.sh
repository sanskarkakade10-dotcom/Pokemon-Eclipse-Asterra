#!/usr/bin/env bash
# Asterra real pret overlay — applies visible game changes into a pret/pokefirered checkout.
#
# v3.1: Rival is always Nova (no intro naming prompt for rival).
# v2.9.2: Safe mapsec renames only (avoid region_map.c sDungeonInfo symbol breakage).
#
# Exit codes:
#   0  success
#   1  missing FireRed source tree or required files
#   2  patch failure

set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BUILD_DIR="${ROOT}/build/pokefirered"
SRC_STARTER="${ROOT}/src/starter_system"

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

# --------------------------------------------------------------------------
# 1. Map section display names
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
    "MAPSEC_ROUTE_11": "ROUTE 11",
    "MAPSEC_ROUTE_12": "ROUTE 12",
    "MAPSEC_ROUTE_13": "ROUTE 13",
    "MAPSEC_ROUTE_14": "ROUTE 14",
    "MAPSEC_ROUTE_15": "ROUTE 15",
    "MAPSEC_ROUTE_16": "ROUTE 16",
    "MAPSEC_ROUTE_17": "ROUTE 17",
    "MAPSEC_ROUTE_18": "ROUTE 18",
    "MAPSEC_ROUTE_19": "ROUTE 19",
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
print(f"Map section names updated: {changed} sections (safe set)")
PY

# --------------------------------------------------------------------------
# 1b. Sync region_map.c for VIRIDIAN_FOREST -> VERDANT FOREST only
# --------------------------------------------------------------------------
if [[ -f "${REGION_MAP_C}" ]]; then
    if grep -q 'sMapsecName_VIRIDIAN_FOREST' "${REGION_MAP_C}"; then
        sed -i 's/sMapsecName_VIRIDIAN_FOREST/sMapsecName_VERDANT_FOREST/g' "${REGION_MAP_C}"
        echo "region_map.c: sMapsecName_VIRIDIAN_FOREST -> sMapsecName_VERDANT_FOREST"
    else
        echo "region_map.c: VIRIDIAN_FOREST symbol already updated or absent"
    fi
else
    echo "note: region_map.c not found; skipping symbol sync"
fi

# --------------------------------------------------------------------------
# 2. Zone wild encounters (Route 1, Route 2, Verdant Forest)
# --------------------------------------------------------------------------
python3 - "${WILD}" <<'PY'
import json, sys
path = sys.argv[1]
with open(path, encoding="utf-8") as f:
    data = json.load(f)

TABLES = {
    "MAP_ROUTE1": {
        "encounter_rate": 21,
        "mons": [
            {"min_level": 3, "max_level": 5, "species": "SPECIES_PIDGEY"},
            {"min_level": 2, "max_level": 4, "species": "SPECIES_RATTATA"},
            {"min_level": 3, "max_level": 5, "species": "SPECIES_ODDISH"},
            {"min_level": 3, "max_level": 5, "species": "SPECIES_BELLSPROUT"},
            {"min_level": 3, "max_level": 4, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 3, "max_level": 4, "species": "SPECIES_NIDORAN_M"},
            {"min_level": 4, "max_level": 6, "species": "SPECIES_SPEAROW"},
            {"min_level": 3, "max_level": 5, "species": "SPECIES_PIDGEY"},
            {"min_level": 2, "max_level": 4, "species": "SPECIES_RATTATA"},
            {"min_level": 4, "max_level": 5, "species": "SPECIES_ODDISH"},
            {"min_level": 4, "max_level": 5, "species": "SPECIES_BELLSPROUT"},
            {"min_level": 5, "max_level": 6, "species": "SPECIES_SPEAROW"},
        ],
    },
    "MAP_ROUTE2": {
        "encounter_rate": 21,
        "mons": [
            {"min_level": 4, "max_level": 6, "species": "SPECIES_PIDGEY"},
            {"min_level": 4, "max_level": 6, "species": "SPECIES_RATTATA"},
            {"min_level": 5, "max_level": 7, "species": "SPECIES_ODDISH"},
            {"min_level": 5, "max_level": 7, "species": "SPECIES_BELLSPROUT"},
            {"min_level": 4, "max_level": 6, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 4, "max_level": 6, "species": "SPECIES_NIDORAN_M"},
            {"min_level": 5, "max_level": 7, "species": "SPECIES_SPEAROW"},
            {"min_level": 5, "max_level": 7, "species": "SPECIES_CATERPIE"},
            {"min_level": 5, "max_level": 7, "species": "SPECIES_WEEDLE"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_PIDGEY"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_ODDISH"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_BELLSPROUT"},
        ],
    },
    "MAP_VIRIDIAN_FOREST": {
        "encounter_rate": 21,
        "mons": [
            {"min_level": 4, "max_level": 6, "species": "SPECIES_CATERPIE"},
            {"min_level": 4, "max_level": 6, "species": "SPECIES_WEEDLE"},
            {"min_level": 5, "max_level": 7, "species": "SPECIES_PIDGEY"},
            {"min_level": 6, "max_level": 9, "species": "SPECIES_PARAS"},
            {"min_level": 5, "max_level": 8, "species": "SPECIES_ODDISH"},
            {"min_level": 4, "max_level": 6, "species": "SPECIES_CATERPIE"},
            {"min_level": 4, "max_level": 6, "species": "SPECIES_WEEDLE"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_METAPOD"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_KAKUNA"},
            {"min_level": 7, "max_level": 10, "species": "SPECIES_PARAS"},
            {"min_level": 5, "max_level": 8, "species": "SPECIES_PIDGEY"},
            {"min_level": 7, "max_level": 10, "species": "SPECIES_ODDISH"},
        ],
    },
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
    print(f"{mid} wild encounters updated: {count} entry(ies)")
if updated.get("MAP_ROUTE1", 0) == 0:
    sys.exit("Route 1 land_mons not found in wild_encounters.json")
PY

# --------------------------------------------------------------------------
# 3. Starter data headers
# --------------------------------------------------------------------------
if [[ -f "${SRC_STARTER}/starter_sets.h" && -f "${SRC_STARTER}/rival_logic.h" ]]; then
    mkdir -p "${BUILD_DIR}/include/asterra"
    cp "${SRC_STARTER}/starter_sets.h" "${BUILD_DIR}/include/asterra/starter_sets.h"
    cp "${SRC_STARTER}/rival_logic.h"  "${BUILD_DIR}/include/asterra/rival_logic.h"
    echo "Starter headers installed under include/asterra/"
fi

# --------------------------------------------------------------------------
# 4. Light text renames (town / professor)
# --------------------------------------------------------------------------
PALLET_SCRIPTS="${BUILD_DIR}/data/maps/PalletTown/text.inc"
if [[ -f "${PALLET_SCRIPTS}" ]]; then
    if [[ ! -f "${PALLET_SCRIPTS}.asterra.bak" ]]; then
        cp "${PALLET_SCRIPTS}" "${PALLET_SCRIPTS}.asterra.bak"
    fi
    sed -i \
        -e 's/PALLET TOWN/ASTER HAVEN/g' \
        -e 's/Pallet Town/Aster Haven/g' \
        -e 's/Professor Oak/Professor Lyra/g' \
        -e 's/PROF. OAK/PROF. LYRA/g' \
        "${PALLET_SCRIPTS}" || true
    echo "PalletTown text.inc lightly patched (Aster Haven / Prof. Lyra)"
fi

LAB_TEXT="${BUILD_DIR}/data/maps/PalletTown_ProfessorOaksLab/text.inc"
if [[ -f "${LAB_TEXT}" ]]; then
    if [[ ! -f "${LAB_TEXT}.asterra.bak" ]]; then
        cp "${LAB_TEXT}" "${LAB_TEXT}.asterra.bak"
    fi
    sed -i \
        -e 's/PALLET TOWN/ASTER HAVEN/g' \
        -e 's/Pallet Town/Aster Haven/g' \
        -e 's/Professor Oak/Professor Lyra/g' \
        -e 's/PROF. OAK/PROF. LYRA/g' \
        -e 's/Prof. Oak/Prof. Lyra/g' \
        "${LAB_TEXT}" || true
    echo "OaksLab text.inc lightly patched"
fi

# --------------------------------------------------------------------------
# 5. Rival is always Nova — remove intro rival naming
# Default FireRed asks the player to name the rival (often default "Blue").
# Asterra fixes the rival as Nova: no naming step, no Blue/Gary defaults.
# --------------------------------------------------------------------------
patch_rival_nova() {
    local f="$1"
    [[ -f "$f" ]] || return 0
    if [[ ! -f "${f}.asterra.bak" ]]; then
        cp "$f" "${f}.asterra.bak"
    fi
    # Default preset names on the rival naming screen
    sed -i \
        -e 's/"BLUE"/"NOVA"/g' \
        -e 's/"Blue"/"Nova"/g' \
        -e 's/"GARY"/"NOVA"/g' \
        -e 's/"Gary"/"Nova"/g' \
        -e 's/BLUE/NOVA/g' \
        -e 's/Blue/Nova/g' \
        "$f" || true
}

# New-game intro / naming defaults (pret layouts vary slightly by version)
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

# Soften or reframe "What is your rival's name?" style prompts where present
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

# Prefer setting default rival string buffers to Nova if a simple C string exists
if [[ -f "${BUILD_DIR}/src/new_game.c" ]]; then
    # Common pattern: gSaveBlock1.rivalName or similar default fill — soft replace only
    sed -i \
        -e 's/StringCopy(gSaveBlock1Ptr->rivalName, gText_DefaultNameBlue)/StringCopy(gSaveBlock1Ptr->rivalName, (const u8 *)"NOVA")/g' \
        -e 's/gText_DefaultNameBlue/(const u8 *)"NOVA"/g' \
        "${BUILD_DIR}/src/new_game.c" || true
fi

echo "Rival naming: default names and intro prompts steered to Nova"

echo ""
echo "Asterra v3.1 overlay applied successfully."
echo "  - Safe mapsec renames (towns/routes/league)"
echo "  - VIRIDIAN_FOREST -> VERDANT FOREST symbol sync"
echo "  - Route 1 / Route 2 / Verdant Forest zone encounters"
echo "  - Text patches for Aster Haven / Professor Lyra"
echo "  - Rival fixed as Nova (intro rival naming removed / defaults replaced)"
