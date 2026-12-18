#!/usr/bin/env bash
# apply_asterra_overlay.sh -- inject Asterra identity into a pret/pokefirered tree.
#
# Run from the Asterra repo root after cloning pret into build/pokefirered:
#   ./tools/apply_asterra_overlay.sh [--pret PATH]
#
# v11.0 -- version bump. Symbol sync from v8.9 preserved so region_map.c compiles after display-name renames.
# Renames region-map *display names* in region_map_sections.json.
# MAPSEC ids stay put. jsonproc derives sMapsecName_* from the names.
# Syncs the dungeon symbols region_map.c hard-references (using the actual
# pret-generated identifiers, including DIGLETT_S_CAVE and SAFARI_ZONE).
# Writes Gen-1 Asterra land tables for early routes and forests.
# Gen 2-9 species remain data-only until an expanded dex base exists.
# Installs Gen I-IX starter headers, Eclipse system flags, and the
# official Asterra map headers (pixel-map geography).
# Patches Aster Haven / Professor Lyra text.
#
# Idempotent. Does not inject trainer parties (those name Gen 2+ species
# that vanilla pokefirered cannot link).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PRET="${PRET:-${ROOT}/build/pokefirered}"

while [[ $# -gt 0 ]]; do
    case "$1" in
        --pret)
            PRET="$2"
            shift 2
            ;;
        -h|--help)
            echo "usage: $0 [--pret PATH]"
            exit 0
            ;;
        *)
            echo "error: unknown argument: $1" >&2
            exit 2
            ;;
    esac
done

die() {
    local code="$1"
    shift
    echo "error: $*" >&2
    exit "$code"
}

[[ -d "$PRET" ]] || die 1 "pret/pokefirered tree not found at $PRET (clone it first)"

MAPSEC="$PRET/src/data/region_map/region_map_sections.json"
WILD="$PRET/src/data/wild_encounters.json"
REGION_MAP_C="$PRET/src/region_map.c"
STARTER_SRC="$ROOT/src/starter_system"
MECH_SRC="$ROOT/src/mechanics/eclipse_systems.h"

[[ -f "$MAPSEC" ]] || die 1 "missing $MAPSEC"
[[ -f "$WILD" ]] || die 1 "missing $WILD"

echo "Applying Asterra overlay (v11.0) to $PRET..."

python3 - "$MAPSEC" <<'PY'
import json
import sys

path = sys.argv[1]
with open(path, encoding="utf-8") as f:
    data = json.load(f)

sections = data.get("map_sections")
if not sections:
    sys.exit("error: no map_sections in region map data")

# Display names only. Ids stay so the FireRed engine still links.
# Geography of the real region lives in data/maps/asterra_map_headers.json.
# Expanded for full official Asterra pixel map adaptation.
RENAMES = {
    "MAPSEC_PALLET_TOWN": "ASTER HAVEN",
    "MAPSEC_VIRIDIAN_CITY": "ECLIPSE HAVEN",
    "MAPSEC_PEWTER_CITY": "SEABREEZE CITY",
    "MAPSEC_CERULEAN_CITY": "AURORA CITY",
    "MAPSEC_VERMILION_CITY": "HARBOR CITY",
    "MAPSEC_LAVENDER_TOWN": "TWILIGHT TOWN",
    "MAPSEC_CELADON_CITY": "STORMPEAK CITY",
    "MAPSEC_FUCHSIA_CITY": "ICEVEIL TOWN",
    "MAPSEC_SAFFRON_CITY": "CELESTIA HIGHLANDS",
    "MAPSEC_CINNABAR_ISLAND": "MIRAGE TOWN",
    "MAPSEC_INDIGO_PLATEAU": "BLACK ECLIPSE ZONE",
    "MAPSEC_VIRIDIAN_FOREST": "VERDANT FOREST",
    "MAPSEC_MT_MOON": "SNOWCREST CAVE",
    "MAPSEC_ROCK_TUNNEL": "GLACIER PASS",
    "MAPSEC_SEAFOAM_ISLANDS": "TIDEFALL ISLAND",
    "MAPSEC_POKEMON_MANSION": "DESERT RUINS",
    "MAPSEC_POKEMON_TOWER": "DUSKWOOD",
    "MAPSEC_POWER_PLANT": "AZURE MARSHES",
    "MAPSEC_DIGLETTS_CAVE": "CRYSTALWOOD FOREST",
    "MAPSEC_KANTO_SAFARI_ZONE": "EMERALD GROVE",
    "MAPSEC_CERULEAN_CAVE": "FROSTPEAK MOUNTAINS",
}

by_id = {sec["id"]: sec for sec in sections if "id" in sec}
missing = [sid for sid in RENAMES if sid not in by_id or "name" not in by_id[sid]]
if missing:
    sys.exit("error: expected map sections missing from pret data: " + ", ".join(missing))

old_to_new = {}
for sid, new_name in RENAMES.items():
    old_name = by_id[sid]["name"]
    if old_name != new_name:
        old_to_new[old_name] = new_name

changed = []
for sec in sections:
    name = sec.get("name")
    if name in old_to_new:
        sec["name"] = old_to_new[name]
        changed.append(sec["id"])
        continue
    if name is not None and name in old_to_new.values():
        others = [s["id"] for s in sections if s is not sec and s.get("name") == name]
        if others:
            sys.exit(f"error: new display name {name!r} collides with {others}")

named = {}
for sec in sections:
    if "name" in sec:
        named.setdefault(sec["name"], []).append(sec)
for name, group in named.items():
    if not any(not s.get("name_clone") for s in group):
        sys.exit(f"error: display name {name!r} exists only as name_clone sections")
    if len(group) > 1 and len({bool(s.get("name_clone")) for s in group}) != 2:
        sys.exit(f"error: duplicated display name {name!r} would duplicate symbols")

def clean(name):
    return "".join("_" if not c.isalnum() else c for c in name)

symbols = {}
for sec in sections:
    if "name" not in sec or sec.get("name_clone"):
        continue
    sym = "sMapsecName_" + clean(sec["name"])
    if sym in symbols:
        sys.exit(f"error: duplicate generated symbol {sym} ({sec['id']} / {symbols[sym]})")
    symbols[sym] = sec["id"]

with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
    f.write("\n")

print(f"Map section display names updated: {len(changed)} section(s)")
PY

if [[ -f "$REGION_MAP_C" ]]; then
    sync_symbol() {
        local old="$1"
        local new="$2"
        if grep -q "$old" "$REGION_MAP_C"; then
            sed -i "s/${old}/${new}/g" "$REGION_MAP_C"
            echo "region_map.c: ${old} -> ${new}"
        fi
    }
    # Actual pret-generated symbols (jsonproc replaces non-ASCII / punctuation)
    sync_symbol "sMapsecName_VIRIDIAN_FOREST" "sMapsecName_VERDANT_FOREST"
    sync_symbol "sMapsecName_MT__MOON" "sMapsecName_SNOWCREST_CAVE"
    sync_symbol "sMapsecName_ROCK_TUNNEL" "sMapsecName_GLACIER_PASS"
    sync_symbol "sMapsecName_SEAFOAM_ISLANDS" "sMapsecName_TIDEFALL_ISLAND"
    sync_symbol "sMapsecName_POK__MON_MANSION" "sMapsecName_DESERT_RUINS"
    sync_symbol "sMapsecName_POK__MON_TOWER" "sMapsecName_DUSKWOOD"
    sync_symbol "sMapsecName_POWER_PLANT" "sMapsecName_AZURE_MARSHES"
    sync_symbol "sMapsecName_DIGLETT_S_CAVE" "sMapsecName_CRYSTALWOOD_FOREST"
    sync_symbol "sMapsecName_SAFARI_ZONE" "sMapsecName_EMERALD_GROVE"
    sync_symbol "sMapsecName_CERULEAN_CAVE" "sMapsecName_FROSTPEAK_MOUNTAINS"

    stale=$(grep -oE "sMapsecName_(VIRIDIAN_FOREST|MT__MOON|ROCK_TUNNEL|SEAFOAM_ISLANDS|POK__MON_MANSION|POK__MON_TOWER|POWER_PLANT|DIGLETT_S_CAVE|SAFARI_ZONE|CERULEAN_CAVE)\\b" "$REGION_MAP_C" | sort -u || true)
    [[ -z "$stale" ]] || die 2 "region_map.c still references renamed symbols: $stale"
else
    echo "note: $REGION_MAP_C not found; skipping symbol sync"
fi

python3 - "$WILD" <<'PY'
import json
import sys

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
    "MAP_ROUTE3": {
        "encounter_rate": 20,
        "mons": [
            {"min_level": 6, "max_level": 8, "species": "SPECIES_SPEAROW"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_PIDGEY"},
            {"min_level": 5, "max_level": 7, "species": "SPECIES_RATTATA"},
            {"min_level": 7, "max_level": 9, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 7, "max_level": 9, "species": "SPECIES_NIDORAN_M"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_MANKEY"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_SPEAROW"},
            {"min_level": 7, "max_level": 9, "species": "SPECIES_PIDGEY"},
            {"min_level": 5, "max_level": 7, "species": "SPECIES_RATTATA"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_MANKEY"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_SPEAROW"},
        ],
    },
    "MAP_ROUTE4": {
        "encounter_rate": 20,
        "mons": [
            {"min_level": 6, "max_level": 8, "species": "SPECIES_SANDSHREW"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_EKANS"},
            {"min_level": 5, "max_level": 7, "species": "SPECIES_RATTATA"},
            {"min_level": 7, "max_level": 9, "species": "SPECIES_SPEAROW"},
            {"min_level": 7, "max_level": 9, "species": "SPECIES_MANKEY"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_SANDSHREW"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_EKANS"},
            {"min_level": 7, "max_level": 9, "species": "SPECIES_RATTATA"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_SPEAROW"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_MANKEY"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_SANDSHREW"},
            {"min_level": 7, "max_level": 9, "species": "SPECIES_EKANS"},
        ],
    },
    "MAP_ROUTE5": {
        "encounter_rate": 20,
        "mons": [
            {"min_level": 8, "max_level": 10, "species": "SPECIES_SANDSHREW"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_EKANS"},
            {"min_level": 7, "max_level": 9, "species": "SPECIES_RATTATA"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_SPEAROW"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_MANKEY"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_SANDSHREW"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_EKANS"},
            {"min_level": 7, "max_level": 9, "species": "SPECIES_RATTATA"},
            {"min_level": 10, "max_level": 12, "species": "SPECIES_SPEAROW"},
            {"min_level": 10, "max_level": 12, "species": "SPECIES_MANKEY"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_SANDSHREW"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_EKANS"},
        ],
    },
    "MAP_ROUTE6": {
        "encounter_rate": 20,
        "mons": [
            {"min_level": 8, "max_level": 10, "species": "SPECIES_PIDGEY"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_SPEAROW"},
            {"min_level": 7, "max_level": 9, "species": "SPECIES_ODDISH"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_BELLSPROUT"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_PARAS"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_PIDGEY"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_SPEAROW"},
            {"min_level": 7, "max_level": 9, "species": "SPECIES_ODDISH"},
            {"min_level": 10, "max_level": 12, "species": "SPECIES_BELLSPROUT"},
            {"min_level": 10, "max_level": 12, "species": "SPECIES_PARAS"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_PIDGEY"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_SPEAROW"},
        ],
    },
    "MAP_ROUTE7": {
        "encounter_rate": 20,
        "mons": [
            {"min_level": 9, "max_level": 11, "species": "SPECIES_PIDGEY"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_SPEAROW"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_ODDISH"},
            {"min_level": 10, "max_level": 12, "species": "SPECIES_BELLSPROUT"},
            {"min_level": 10, "max_level": 12, "species": "SPECIES_PARAS"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_PIDGEY"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_SPEAROW"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_ODDISH"},
            {"min_level": 11, "max_level": 13, "species": "SPECIES_BELLSPROUT"},
            {"min_level": 11, "max_level": 13, "species": "SPECIES_PARAS"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_PIDGEY"},
            {"min_level": 10, "max_level": 12, "species": "SPECIES_SPEAROW"},
        ],
    },
    "MAP_ROUTE11": {
        "encounter_rate": 20,
        "mons": [
            {"min_level": 8, "max_level": 10, "species": "SPECIES_PIDGEY"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_SPEAROW"},
            {"min_level": 7, "max_level": 9, "species": "SPECIES_RATTATA"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_NIDORAN_M"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_ODDISH"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_PIDGEY"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_SPEAROW"},
            {"min_level": 7, "max_level": 9, "species": "SPECIES_RATTATA"},
            {"min_level": 10, "max_level": 12, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 8, "max_level": 10, "species": "SPECIES_BELLSPROUT"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_ODDISH"},
        ],
    },
    "MAP_ROUTE12": {
        "encounter_rate": 20,
        "mons": [
            {"min_level": 10, "max_level": 12, "species": "SPECIES_PIDGEY"},
            {"min_level": 10, "max_level": 12, "species": "SPECIES_SPEAROW"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_ODDISH"},
            {"min_level": 11, "max_level": 13, "species": "SPECIES_BELLSPROUT"},
            {"min_level": 11, "max_level": 13, "species": "SPECIES_PARAS"},
            {"min_level": 10, "max_level": 12, "species": "SPECIES_PIDGEY"},
            {"min_level": 10, "max_level": 12, "species": "SPECIES_SPEAROW"},
            {"min_level": 9, "max_level": 11, "species": "SPECIES_ODDISH"},
            {"min_level": 12, "max_level": 14, "species": "SPECIES_BELLSPROUT"},
            {"min_level": 12, "max_level": 14, "species": "SPECIES_PARAS"},
            {"min_level": 10, "max_level": 12, "species": "SPECIES_PIDGEY"},
            {"min_level": 11, "max_level": 13, "species": "SPECIES_SPEAROW"},
        ],
    },
    "MAP_ROUTE13": {
        "encounter_rate": 20,
        "mons": [
            {"min_level": 12, "max_level": 14, "species": "SPECIES_PIDGEY"},
            {"min_level": 12, "max_level": 14, "species": "SPECIES_SPEAROW"},
            {"min_level": 11, "max_level": 13, "species": "SPECIES_ODDISH"},
            {"min_level": 13, "max_level": 15, "species": "SPECIES_BELLSPROUT"},
            {"min_level": 13, "max_level": 15, "species": "SPECIES_PARAS"},
            {"min_level": 12, "max_level": 14, "species": "SPECIES_PIDGEY"},
            {"min_level": 12, "max_level": 14, "species": "SPECIES_SPEAROW"},
            {"min_level": 11, "max_level": 13, "species": "SPECIES_ODDISH"},
            {"min_level": 14, "max_level": 16, "species": "SPECIES_BELLSPROUT"},
            {"min_level": 14, "max_level": 16, "species": "SPECIES_PARAS"},
            {"min_level": 12, "max_level": 14, "species": "SPECIES_PIDGEY"},
            {"min_level": 13, "max_level": 15, "species": "SPECIES_SPEAROW"},
        ],
    },
    "MAP_ROUTE15": {
        "encounter_rate": 20,
        "mons": [
            {"min_level": 14, "max_level": 16, "species": "SPECIES_PIDGEY"},
            {"min_level": 14, "max_level": 16, "species": "SPECIES_SPEAROW"},
            {"min_level": 13, "max_level": 15, "species": "SPECIES_RATTATA"},
            {"min_level": 15, "max_level": 17, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 15, "max_level": 17, "species": "SPECIES_NIDORAN_M"},
            {"min_level": 14, "max_level": 16, "species": "SPECIES_MANKEY"},
            {"min_level": 14, "max_level": 16, "species": "SPECIES_PIDGEY"},
            {"min_level": 14, "max_level": 16, "species": "SPECIES_SPEAROW"},
            {"min_level": 13, "max_level": 15, "species": "SPECIES_RATTATA"},
            {"min_level": 16, "max_level": 18, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 14, "max_level": 16, "species": "SPECIES_MANKEY"},
            {"min_level": 15, "max_level": 17, "species": "SPECIES_SPEAROW"},
        ],
    },
    "MAP_ROUTE16": {
        "encounter_rate": 20,
        "mons": [
            {"min_level": 15, "max_level": 17, "species": "SPECIES_PIDGEY"},
            {"min_level": 15, "max_level": 17, "species": "SPECIES_SPEAROW"},
            {"min_level": 14, "max_level": 16, "species": "SPECIES_RATTATA"},
            {"min_level": 16, "max_level": 18, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 16, "max_level": 18, "species": "SPECIES_NIDORAN_M"},
            {"min_level": 15, "max_level": 17, "species": "SPECIES_MANKEY"},
            {"min_level": 15, "max_level": 17, "species": "SPECIES_PIDGEY"},
            {"min_level": 15, "max_level": 17, "species": "SPECIES_SPEAROW"},
            {"min_level": 14, "max_level": 16, "species": "SPECIES_RATTATA"},
            {"min_level": 17, "max_level": 19, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 15, "max_level": 17, "species": "SPECIES_MANKEY"},
            {"min_level": 16, "max_level": 18, "species": "SPECIES_SPEAROW"},
        ],
    },
    "MAP_ROUTE17": {
        "encounter_rate": 20,
        "mons": [
            {"min_level": 16, "max_level": 18, "species": "SPECIES_PIDGEY"},
            {"min_level": 16, "max_level": 18, "species": "SPECIES_SPEAROW"},
            {"min_level": 15, "max_level": 17, "species": "SPECIES_RATTATA"},
            {"min_level": 17, "max_level": 19, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 17, "max_level": 19, "species": "SPECIES_NIDORAN_M"},
            {"min_level": 16, "max_level": 18, "species": "SPECIES_MANKEY"},
            {"min_level": 16, "max_level": 18, "species": "SPECIES_PIDGEY"},
            {"min_level": 16, "max_level": 18, "species": "SPECIES_SPEAROW"},
            {"min_level": 15, "max_level": 17, "species": "SPECIES_RATTATA"},
            {"min_level": 18, "max_level": 20, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 16, "max_level": 18, "species": "SPECIES_MANKEY"},
            {"min_level": 17, "max_level": 19, "species": "SPECIES_SPEAROW"},
        ],
    },
    "MAP_ROUTE18": {
        "encounter_rate": 20,
        "mons": [
            {"min_level": 17, "max_level": 19, "species": "SPECIES_PIDGEY"},
            {"min_level": 17, "max_level": 19, "species": "SPECIES_SPEAROW"},
            {"min_level": 16, "max_level": 18, "species": "SPECIES_RATTATA"},
            {"min_level": 18, "max_level": 20, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 18, "max_level": 20, "species": "SPECIES_NIDORAN_M"},
            {"min_level": 17, "max_level": 19, "species": "SPECIES_MANKEY"},
            {"min_level": 17, "max_level": 19, "species": "SPECIES_PIDGEY"},
            {"min_level": 17, "max_level": 19, "species": "SPECIES_SPEAROW"},
            {"min_level": 16, "max_level": 18, "species": "SPECIES_RATTATA"},
            {"min_level": 19, "max_level": 21, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 17, "max_level": 19, "species": "SPECIES_MANKEY"},
            {"min_level": 18, "max_level": 20, "species": "SPECIES_SPEAROW"},
        ],
    },
    "MAP_ROUTE19": {
        "encounter_rate": 20,
        "mons": [
            {"min_level": 18, "max_level": 20, "species": "SPECIES_PIDGEY"},
            {"min_level": 18, "max_level": 20, "species": "SPECIES_SPEAROW"},
            {"min_level": 17, "max_level": 19, "species": "SPECIES_RATTATA"},
            {"min_level": 19, "max_level": 21, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 19, "max_level": 21, "species": "SPECIES_NIDORAN_M"},
            {"min_level": 18, "max_level": 20, "species": "SPECIES_MANKEY"},
            {"min_level": 18, "max_level": 20, "species": "SPECIES_PIDGEY"},
            {"min_level": 18, "max_level": 20, "species": "SPECIES_SPEAROW"},
            {"min_level": 17, "max_level": 19, "species": "SPECIES_RATTATA"},
            {"min_level": 20, "max_level": 22, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 18, "max_level": 20, "species": "SPECIES_MANKEY"},
            {"min_level": 19, "max_level": 21, "species": "SPECIES_SPEAROW"},
        ],
    },
    "MAP_ROUTE22": {
        "encounter_rate": 20,
        "mons": [
            {"min_level": 5, "max_level": 7, "species": "SPECIES_RATTATA"},
            {"min_level": 5, "max_level": 7, "species": "SPECIES_SPEAROW"},
            {"min_level": 4, "max_level": 6, "species": "SPECIES_PIDGEY"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_NIDORAN_M"},
            {"min_level": 5, "max_level": 7, "species": "SPECIES_MANKEY"},
            {"min_level": 5, "max_level": 7, "species": "SPECIES_RATTATA"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_SPEAROW"},
            {"min_level": 4, "max_level": 6, "species": "SPECIES_PIDGEY"},
            {"min_level": 7, "max_level": 9, "species": "SPECIES_NIDORAN_F"},
            {"min_level": 5, "max_level": 7, "species": "SPECIES_MANKEY"},
            {"min_level": 6, "max_level": 8, "species": "SPECIES_SPEAROW"},
        ],
    },
}

seen = set()
for group in data.get("wild_encounter_groups", []):
    for enc in group.get("encounters", []):
        mid = enc.get("map")
        if mid in TABLES and "land_mons" in enc:
            enc["land_mons"] = {
                "encounter_rate": TABLES[mid]["encounter_rate"],
                "mons": [dict(mon) for mon in TABLES[mid]["mons"]],
            }
            seen.add(mid)

if "MAP_ROUTE1" not in seen:
    sys.exit("error: MAP_ROUTE1 land_mons table not present in pret wild_encounters.json")

with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
    f.write("\n")

for mid in sorted(seen):
    print(f"{mid} land encounters written ({len(TABLES[mid]['mons'])} slots)")
PY

if [[ -f "$STARTER_SRC/starter_sets.h" && -f "$STARTER_SRC/rival_logic.h" ]]; then
    mkdir -p "$PRET/include/asterra"
    cp -f "$STARTER_SRC/starter_sets.h" "$PRET/include/asterra/starter_sets.h"
    cp -f "$STARTER_SRC/rival_logic.h" "$PRET/include/asterra/rival_logic.h"
    echo "Starter headers installed under include/asterra/"
else
    die 1 "starter headers missing from $STARTER_SRC"
fi

if [[ -f "$MECH_SRC" ]]; then
    cp -f "$MECH_SRC" "$PRET/include/asterra/eclipse_systems.h"
    echo "Eclipse system header installed (not linked into vanilla pret)"
fi

mkdir -p "$PRET/data/maps/asterra"
cp -f "$ROOT/data/maps/asterra_map_headers.json" "$PRET/data/maps/asterra/asterra_map_headers.json"

patch_text() {
    local file="$1"
    [[ -f "$file" ]] || return 0
    sed -i \
        -e 's/PALLET TOWN/ASTER HAVEN/g' \
        -e 's/Pallet Town/Aster Haven/g' \
        -e 's/VIRIDIAN CITY/ECLIPSE HAVEN/g' \
        -e 's/Viridian City/Eclipse Haven/g' \
        -e 's/PEWTER CITY/SEABREEZE CITY/g' \
        -e 's/Pewter City/Seabreeze City/g' \
        -e 's/CERULEAN CITY/AURORA CITY/g' \
        -e 's/Cerulean City/Aurora City/g' \
        -e 's/VERMILION CITY/HARBOR CITY/g' \
        -e 's/Vermilion City/Harbor City/g' \
        -e 's/LAVENDER TOWN/TWILIGHT TOWN/g' \
        -e 's/Lavender Town/Twilight Town/g' \
        -e 's/CELADON CITY/STORMPEAK CITY/g' \
        -e 's/Celadon City/Stormpeak City/g' \
        -e 's/FUCHSIA CITY/ICEVEIL TOWN/g' \
        -e 's/Fuchsia City/Iceveil Town/g' \
        -e 's/SAFFRON CITY/CELESTIA HIGHLANDS/g' \
        -e 's/Saffron City/Celestia Highlands/g' \
        -e 's/CINNABAR ISLAND/MIRAGE TOWN/g' \
        -e 's/Cinnabar Island/Mirage Town/g' \
        -e 's/VIRIDIAN FOREST/VERDANT FOREST/g' \
        -e 's/Viridian Forest/Verdant Forest/g' \
        -e 's/Professor Oak/Professor Lyra/g' \
        -e 's/PROF\. OAK/PROF. LYRA/g' \
        -e 's/Prof\. Oak/Prof. Lyra/g' \
        -e 's/"OAK:/"LYRA:/g' \
        -e 's/OAK POKéMON RESEARCH LAB/LYRA POKéMON RESEARCH LAB/g' \
        "$file"
    echo "text patched: ${file#"$PRET"/}"
}

patch_text "$PRET/data/maps/PalletTown/text.inc"
patch_text "$PRET/data/maps/PalletTown_ProfessorOaksLab/text.inc"
patch_text "$PRET/data/maps/ViridianCity/text.inc"
patch_text "$PRET/data/maps/PewterCity/text.inc"
patch_text "$PRET/data/maps/CeruleanCity/text.inc"
patch_text "$PRET/data/maps/VermilionCity/text.inc"
patch_text "$PRET/data/maps/LavenderTown/text.inc"
patch_text "$PRET/data/maps/CeladonCity/text.inc"
patch_text "$PRET/data/maps/FuchsiaCity/text.inc"
patch_text "$PRET/data/maps/SaffronCity/text.inc"
patch_text "$PRET/data/maps/CinnabarIsland/text.inc"
patch_text "$PRET/data/maps/ViridianForest/text.inc"

echo ""
echo "Asterra overlay (v11.0) applied."
echo "  Region names (expanded for official pixel map), expanded route encounters, Lyra text, starter headers."
echo "  Official map geography is in data/maps/asterra_map_headers.json."
echo "  Gen 2-9 battles, unique layouts, and Eclipse Mega/Dynamax/Z still need an expanded base."
exit 0
