#!/usr/bin/env bash
# Asterra real pret overlay — applies visible game changes into a pret/pokefirered checkout.
#
# v2.9.1: Zone encounters + correct region_map.c symbol sync after mapsec renames.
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
# 1. Map section display names (full Asterra adaptation from official pixel map)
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
    "MAPSEC_MT_MOON": "SNOWCREST CAVE",
    "MAPSEC_ROCK_TUNNEL": "GLACIER PASS",
    "MAPSEC_POWER_PLANT": "ICEVEIL TOWN",
    "MAPSEC_SEAFOAM_ISLANDS": "MISTRAL ISLE",
    "MAPSEC_VICTORY_ROAD": "FROSTPEAK MOUNTAINS",
    "MAPSEC_DIGLETTS_CAVE": "DESERT RUINS",
    "MAPSEC_SAFARI_ZONE": "CRYSTALWOOD FOREST",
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
print(f"Map section names updated: {changed} sections (full Asterra adaptation)")
PY

# --------------------------------------------------------------------------
# 1b. Sync region_map.c symbols
# pret generates sMapsecName_* from the display name string in region_map_sections.json.
# region_map.c hardcodes some of those for sDungeonInfo[]. Keep them in sync.
# Exact symbols observed in pret (note MT__MOON double underscore, DIGLETT_S_CAVE).
# --------------------------------------------------------------------------
if [[ -f "${REGION_MAP_C}" ]]; then
    # Forest / pass
    sed -i 's/sMapsecName_VIRIDIAN_FOREST/sMapsecName_VERDANT_FOREST/g' "${REGION_MAP_C}" || true
    sed -i 's/sMapsecName_ROCK_TUNNEL/sMapsecName_GLACIER_PASS/g' "${REGION_MAP_C}" || true
    # Dungeons — match exact pret symbols (from CI failure)
    sed -i 's/sMapsecName_MT__MOON/sMapsecName_SNOWCREST_CAVE/g' "${REGION_MAP_C}" || true
    sed -i 's/sMapsecName_MT_MOON/sMapsecName_SNOWCREST_CAVE/g' "${REGION_MAP_C}" || true
    sed -i 's/sMapsecName_DIGLETT_S_CAVE/sMapsecName_DESERT_RUINS/g' "${REGION_MAP_C}" || true
    sed -i 's/sMapsecName_DIGLETTS_CAVE/sMapsecName_DESERT_RUINS/g' "${REGION_MAP_C}" || true
    sed -i 's/sMapsecName_SEAFOAM_ISLANDS/sMapsecName_MISTRAL_ISLE/g' "${REGION_MAP_C}" || true
    sed -i 's/sMapsecName_POWER_PLANT/sMapsecName_ICEVEIL_TOWN/g' "${REGION_MAP_C}" || true
    sed -i 's/sMapsecName_VICTORY_ROAD/sMapsecName_FROSTPEAK_MOUNTAINS/g' "${REGION_MAP_C}" || true
    sed -i 's/sMapsecName_SAFARI_ZONE/sMapsecName_CRYSTALWOOD_FOREST/g' "${REGION_MAP_C}" || true
    echo "region_map.c: dungeon/mapsec symbols synced for Asterra renames"
else
    echo "note: region_map.c not found; skipping symbol sync"
fi

# --------------------------------------------------------------------------
# 2. Zone wild encounters (Route 1, Route 2, Verdant Forest) — Gen 1-3 only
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
# 4. Light text renames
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

echo ""
echo "Asterra v2.9.1 overlay applied successfully."
echo "  - Map names from official pixel map"
echo "  - region_map.c dungeon symbols synced (MT__MOON, DIGLETT_S_CAVE, SEAFOAM, POWER_PLANT, ...)"
echo "  - Route 1 / Route 2 / Verdant Forest zone encounters"
echo "  - Text patches for Aster Haven / Professor Lyra"
