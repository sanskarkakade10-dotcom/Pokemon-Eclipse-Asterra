#!/usr/bin/env bash
# Asterra real pret overlay — applies visible game changes into a pret/pokefirered checkout.
#
# This is the first integration that actually changes the playable ROM:
#   1. Map section display names (Pallet Town -> Aster Haven, etc.)
#   2. Route 1 wild encounters (more varied Gen 1 mix)
#   3. region_map.c symbol fixes for renamed dungeon mapsecs
#   4. Starter data headers (for later script wiring)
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
# 1. Map section display names (what the player sees when entering a location)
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
print(f"Map section names updated: {changed} sections")
PY

# --------------------------------------------------------------------------
# 1b. pret generates sMapsecName_* symbols from the display name string.
#     region_map.c hardcodes some of those symbols for dungeon entries.
#     Keep C references in sync with renamed names.
# --------------------------------------------------------------------------
if [[ -f "${REGION_MAP_C}" ]]; then
    # VIRIDIAN FOREST -> VERDANT FOREST  =>  sMapsecName_VIRIDIAN_FOREST -> sMapsecName_VERDANT_FOREST
    if grep -q 'sMapsecName_VIRIDIAN_FOREST' "${REGION_MAP_C}"; then
        sed -i 's/sMapsecName_VIRIDIAN_FOREST/sMapsecName_VERDANT_FOREST/g' "${REGION_MAP_C}"
        echo "region_map.c: sMapsecName_VIRIDIAN_FOREST -> sMapsecName_VERDANT_FOREST"
    fi
else
    echo "note: region_map.c not found; skipping symbol sync"
fi

# --------------------------------------------------------------------------
# 2. Route 1 wild encounters
# --------------------------------------------------------------------------
python3 - "${WILD}" <<'PY'
import json, sys
path = sys.argv[1]
with open(path, encoding="utf-8") as f:
    data = json.load(f)

new_route1_land = {
    "encounter_rate": 21,
    "mons": [
        {"min_level": 3, "max_level": 3, "species": "SPECIES_PIDGEY"},
        {"min_level": 3, "max_level": 3, "species": "SPECIES_RATTATA"},
        {"min_level": 3, "max_level": 3, "species": "SPECIES_ODDISH"},
        {"min_level": 3, "max_level": 3, "species": "SPECIES_BELLSPROUT"},
        {"min_level": 2, "max_level": 2, "species": "SPECIES_PIDGEY"},
        {"min_level": 2, "max_level": 2, "species": "SPECIES_RATTATA"},
        {"min_level": 3, "max_level": 3, "species": "SPECIES_NIDORAN_F"},
        {"min_level": 3, "max_level": 3, "species": "SPECIES_NIDORAN_M"},
        {"min_level": 4, "max_level": 4, "species": "SPECIES_PIDGEY"},
        {"min_level": 4, "max_level": 4, "species": "SPECIES_SPEAROW"},
        {"min_level": 5, "max_level": 5, "species": "SPECIES_ODDISH"},
        {"min_level": 4, "max_level": 4, "species": "SPECIES_BELLSPROUT"},
    ],
}

updated = 0
for group in data.get("wild_encounter_groups", []):
    for enc in group.get("encounters", []):
        if enc.get("map") == "MAP_ROUTE1" and "land_mons" in enc:
            enc["land_mons"] = new_route1_land
            updated += 1

with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
    f.write("\n")
print(f"Route 1 wild encounters updated: {updated} entry(ies)")
if updated == 0:
    sys.exit("Route 1 land_mons not found in wild_encounters.json")
PY

# --------------------------------------------------------------------------
# 3. Starter data headers (future script wiring)
# --------------------------------------------------------------------------
if [[ -f "${SRC_STARTER}/starter_sets.h" && -f "${SRC_STARTER}/rival_logic.h" ]]; then
    mkdir -p "${BUILD_DIR}/include/asterra"
    cp "${SRC_STARTER}/starter_sets.h" "${BUILD_DIR}/include/asterra/starter_sets.h"
    cp "${SRC_STARTER}/rival_logic.h"  "${BUILD_DIR}/include/asterra/rival_logic.h"
    echo "Starter headers installed under include/asterra/"
fi

# --------------------------------------------------------------------------
# 4. Light text renames in Pallet Town / lab scripts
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
else
    echo "note: PalletTown text.inc not found; map name + encounters still applied"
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
echo "Asterra v2.6 real pret overlay applied successfully."
echo "  - Map names: Aster Haven, Eclipse Haven, Verdant Forest, ..."
echo "  - region_map.c symbols synced for dungeon name renames"
echo "  - Route 1: Oddish, Bellsprout, Nidoran, Spearow mixed in"
echo "  - Text: Aster Haven / Professor Lyra where files exist"
