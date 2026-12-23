#!/usr/bin/env bash
# apply_asterra_overlay.sh -- inject Asterra identity into a pret/pokefirered tree.
#
# v16.4 -- data-first overlay. Renames only sections that are not hard-coded
# as sMapsecName_* in region_map.c's dungeon table, so the build compiles.
# Gen-1 wild tables for early routes. Idempotent. Strategy retained from v11.9 for green CI.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PRET="${PRET:-${ROOT}/build/pokefirered}"

while [[ $# -gt 0 ]]; do
    case "$1" in
        --pret) PRET="$2"; shift 2 ;;
        -h|--help) echo "usage: $0 [--pret PATH]"; exit 0 ;;
        *) echo "error: unknown argument: $1" >&2; exit 2 ;;
    esac
done

die() { echo "error: $*" >&2; exit 1; }

[[ -d "$PRET" ]] || die "pret/pokefirered tree not found at $PRET (clone it first)"

MAPSEC="$PRET/src/data/region_map/region_map_sections.json"
WILD="$PRET/src/data/wild_encounters.json"

[[ -f "$MAPSEC" ]] || die "missing $MAPSEC"
[[ -f "$WILD" ]] || die "missing $WILD"

echo "Applying Asterra overlay (v16.4) to $PRET..."

python3 - "$PRET" "$MAPSEC" "$WILD" << 'PY'
import json, sys
from pathlib import Path

pret = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
mapsec_path = Path(sys.argv[2])
wild_path = Path(sys.argv[3])

# Only rename sections that are not referenced by hard-coded sMapsecName_* in region_map.c dungeon table.
# This keeps the build green while still adapting city/route display names from the Asterra map.
RENAMES = {
    "PALLET TOWN": "ASTER HAVEN",
    "VIRIDIAN CITY": "ECLIPSE HAVEN",
    "PEWTER CITY": "SEABREEZE CITY",
    "CERULEAN CITY": "AURORA CITY",
    "LAVENDER TOWN": "TWILIGHT TOWN",
    "VERMILION CITY": "HARBOR CITY",
    "CELADON CITY": "STORMPEAK CITY",
    "FUCHSIA CITY": "ICEVEIL TOWN",
    "SAFFRON CITY": "CELESTIA HIGHLANDS",
    "CINNABAR ISLAND": "MIRAGE TOWN",
    "INDIGO PLATEAU": "BLACK ECLIPSE ZONE",
    # Landmark/dungeon names left as-is for now (VIRIDIAN FOREST, MT. MOON, etc.)
    # so region_map.c sDungeonInfo symbols remain valid.
    "ROUTE 1": "ROUTE 1",
    "ROUTE 2": "ROUTE 2",
    "ROUTE 3": "ROUTE 3",
    "ROUTE 4": "ROUTE 4",
    "ROUTE 5": "ROUTE 5",
    "ROUTE 6": "ROUTE 6",
    "ROUTE 7": "ROUTE 7",
    "ROUTE 11": "ROUTE 11",
    "ROUTE 12": "ROUTE 12",
    "ROUTE 13": "ROUTE 13",
    "ROUTE 15": "ROUTE 15",
    "ROUTE 16": "ROUTE 16",
    "ROUTE 17": "ROUTE 17",
    "ROUTE 18": "ROUTE 18",
    "ROUTE 19": "ROUTE 19",
    "ROUTE 22": "ROUTE 22",
}

with open(mapsec_path) as f:
    data = json.load(f)

changed = 0
sections = data.get("map_sections", data if isinstance(data, list) else [])
for entry in sections:
    name = entry.get("name", "")
    if name in RENAMES:
        entry["name"] = RENAMES[name]
        changed += 1

with open(mapsec_path, "w") as f:
    json.dump(data, f, indent=2)
print(f"Renamed {changed} map sections (dungeon landmarks left unchanged for symbol safety)")

# Minimal Gen-1 land encounters for early routes / forests
WILD_TABLES = {
    "ROUTE_1": [
        {"min_level": 2, "max_level": 4, "species": "SPECIES_ODDISH"},
        {"min_level": 2, "max_level": 4, "species": "SPECIES_BELLSPROUT"},
        {"min_level": 3, "max_level": 5, "species": "SPECIES_PIDGEY"},
        {"min_level": 2, "max_level": 4, "species": "SPECIES_RATTATA"},
        {"min_level": 3, "max_level": 5, "species": "SPECIES_SPEAROW"},
    ],
    "ROUTE_2": [
        {"min_level": 3, "max_level": 5, "species": "SPECIES_CATERPIE"},
        {"min_level": 3, "max_level": 5, "species": "SPECIES_WEEDLE"},
        {"min_level": 4, "max_level": 6, "species": "SPECIES_PIDGEY"},
        {"min_level": 3, "max_level": 5, "species": "SPECIES_ODDISH"},
        {"min_level": 4, "max_level": 6, "species": "SPECIES_NIDORAN_F"},
    ],
    "VIRIDIAN_FOREST": [
        {"min_level": 3, "max_level": 5, "species": "SPECIES_CATERPIE"},
        {"min_level": 3, "max_level": 5, "species": "SPECIES_WEEDLE"},
        {"min_level": 4, "max_level": 6, "species": "SPECIES_PIKACHU"},
        {"min_level": 3, "max_level": 5, "species": "SPECIES_ODDISH"},
        {"min_level": 4, "max_level": 6, "species": "SPECIES_BELLSPROUT"},
    ],
}

with open(wild_path) as f:
    wild = json.load(f)

for area in wild.get("wild_encounter_groups", [{}])[0].get("encounters", []):
    map_name = area.get("map", "")
    if map_name in WILD_TABLES and "land_mons" in area:
        area["land_mons"]["mons"] = WILD_TABLES[map_name]
        print(f"Updated land table for {map_name}")

with open(wild_path, "w") as f:
    json.dump(wild, f, indent=2)

print("Asterra overlay data applied (v16.4)")
PY

# Install starter headers if present
if [[ -d "$ROOT/src/starter_system" ]]; then
    mkdir -p "$PRET/include/asterra"
    cp -f "$ROOT/src/starter_system/"*.h "$PRET/include/asterra/" 2>/dev/null || true
    echo "Installed Asterra starter headers"
fi

if [[ -f "$ROOT/src/mechanics/eclipse_systems.h" ]]; then
    mkdir -p "$PRET/include/asterra"
    cp -f "$ROOT/src/mechanics/eclipse_systems.h" "$PRET/include/asterra/" || true
    echo "Installed Eclipse systems header"
fi

echo "Asterra overlay (v16.4) applied."
