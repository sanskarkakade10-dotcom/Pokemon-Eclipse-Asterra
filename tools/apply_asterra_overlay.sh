#!/usr/bin/env bash
# apply_asterra_overlay.sh — inject Asterra identity into a pret/pokefirered tree.
#
# Run from the Asterra repo root after cloning pret into build/pokefirered:
#   ./tools/apply_asterra_overlay.sh [--pret PATH]
# or point it anywhere with:  PRET=/path/to/pokefirered ./tools/apply_asterra_overlay.sh
#
# v6.7 — build-repair overlay. What it actually changes in the pret tree:
#   1. Region-map section *display names* in
#      src/data/region_map/region_map_sections.json. pret's jsonproc derives the
#      sMapsecName_* symbols and the in-game map-name strings from this file, so
#      the rename survives into the built ROM without touching constants
#      (rewriting the generated constants header is both a no-op before the
#      build and a hard build break afterwards — that was the v6.6 regression).
#   2. sMapsecName_* symbol sync in src/region_map.c for the dungeon/area
#      sections that file hard-references (Mt. Moon, Rock Tunnel, Seafoam,
#      Pokémon Mansion, Viridian Forest).
#   3. Gen-1 Asterra land encounter tables for Route 1, Route 2 and
#      Verdant Forest in src/data/wild_encounters.json.
#   4. Gen I-IX starter headers under include/asterra/ plus the design-side
#      copy of the Asterra map headers.
#   5. Light Aster Haven / Professor Lyra text patches.
#
# The script is idempotent: running it twice produces the same tree.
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

[[ -f "$MAPSEC" ]] || die 1 "missing $MAPSEC"
[[ -f "$WILD" ]] || die 1 "missing $WILD"

echo "Applying Asterra overlay (v6.7) to $PRET..."

# ---------------------------------------------------------------------------
# 1. Region map section display names
#
# Only display names are renamed — MAPSEC_* ids stay untouched. Dungeon names
# that region_map.c references through a generated symbol are renamed too, and
# step 2 keeps those C references in sync.
# ---------------------------------------------------------------------------
python3 - "$MAPSEC" <<'PY'
import json
import re
import sys

path = sys.argv[1]
with open(path, encoding="utf-8") as f:
    data = json.load(f)

sections = data.get("map_sections")
if not sections:
    sys.exit("error: no map_sections in region map data")

# MAPSEC id -> new display name (Asterra identity on the official pixel map).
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
}

by_id = {sec["id"]: sec for sec in sections if "id" in sec}

missing = [sid for sid in RENAMES if sid not in by_id or "name" not in by_id[sid]]
if missing:
    sys.exit("error: expected map sections missing from pret data: " + ", ".join(missing))

# Old display name -> new display name. Applied by name so that name_clone
# companion sections (e.g. a route's Poké Center) follow their parent section
# and keep their _Clone symbol resolvable.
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
    # Guard: only known companion (name_clone) sections may share a renamed name.
    if name is not None and name in old_to_new.values():
        others = [s["id"] for s in sections if s is not sec and s.get("name") == name]
        if others:
            sys.exit(f"error: new display name {name!r} collides with {others}")

# Every _Clone symbol needs a matching non-clone section with the same name.
named = {}
for sec in sections:
    if "name" in sec:
        named.setdefault(sec["name"], []).append(sec)
for name, group in named.items():
    if not any(not s.get("name_clone") for s in group):
        sys.exit(f"error: display name {name!r} exists only as name_clone sections")
    if len(group) > 1 and len({bool(s.get("name_clone")) for s in group}) != 2:
        sys.exit(f"error: duplicated display name {name!r} would duplicate symbols")

# Symbols are generated as sMapsecName_<cleanString(name)>; mirror pret's
# cleanString so a bad name fails here instead of in the C build.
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
for sid in sorted(changed):
    print(f"  {sid} -> {by_id[sid]['name']}")
PY

# ---------------------------------------------------------------------------
# 2. Keep region_map.c dungeon name symbols in sync with the renames above.
# ---------------------------------------------------------------------------
if [[ -f "$REGION_MAP_C" ]]; then
    sync_symbol() {
        local old="$1"
        local new="$2"
        if grep -q "$old" "$REGION_MAP_C"; then
            sed -i "s/${old}/${new}/g" "$REGION_MAP_C"
            echo "region_map.c: ${old} -> ${new}"
        fi
    }
    sync_symbol "sMapsecName_VIRIDIAN_FOREST" "sMapsecName_VERDANT_FOREST"
    sync_symbol "sMapsecName_MT__MOON" "sMapsecName_SNOWCREST_CAVE"
    sync_symbol "sMapsecName_ROCK_TUNNEL" "sMapsecName_GLACIER_PASS"
    sync_symbol "sMapsecName_SEAFOAM_ISLANDS" "sMapsecName_TIDEFALL_ISLAND"
    sync_symbol "sMapsecName_POK__MON_MANSION" "sMapsecName_DESERT_RUINS"

    stale=$(grep -oE "sMapsecName_(VIRIDIAN_FOREST|MT__MOON|ROCK_TUNNEL|SEAFOAM_ISLANDS|POK__MON_MANSION)\b" "$REGION_MAP_C" | sort -u || true)
    [[ -z "$stale" ]] || die 2 "region_map.c still references renamed symbols: $stale"
else
    echo "note: $REGION_MAP_C not found; skipping symbol sync"
fi

# ---------------------------------------------------------------------------
# 3. Asterra land encounters (Gen 1 species; Gen 2+ need an expanded base)
# ---------------------------------------------------------------------------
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
}

seen = set()
updated = 0
for group in data.get("wild_encounter_groups", []):
    for enc in group.get("encounters", []):
        mid = enc.get("map")
        if mid in TABLES and "land_mons" in enc:
            enc["land_mons"] = {
                "encounter_rate": TABLES[mid]["encounter_rate"],
                "mons": [dict(mon) for mon in TABLES[mid]["mons"]],
            }
            seen.add(mid)
            updated += 1

if "MAP_ROUTE1" not in seen:
    sys.exit("error: MAP_ROUTE1 land_mons table not present in pret wild_encounters.json")

with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
    f.write("\n")

for mid in sorted(seen):
    print(f"{mid} land encounters written ({len(TABLES[mid]['mons'])} slots)")
if len(seen) != len(TABLES):
    print("note: some Asterra tables had no matching pret encounter block (see data/encounters/)")
PY

# ---------------------------------------------------------------------------
# 4. Starter headers + design-side map data
# ---------------------------------------------------------------------------
if [[ -f "$STARTER_SRC/starter_sets.h" && -f "$STARTER_SRC/rival_logic.h" ]]; then
    mkdir -p "$PRET/include/asterra"
    cp -f "$STARTER_SRC/starter_sets.h" "$PRET/include/asterra/starter_sets.h"
    cp -f "$STARTER_SRC/rival_logic.h" "$PRET/include/asterra/rival_logic.h"
    echo "Starter headers installed under include/asterra/"
else
    die 1 "starter headers missing from $STARTER_SRC"
fi

mkdir -p "$PRET/data/maps/asterra"
cp -f "$ROOT/data/maps/asterra_map_headers.json" "$PRET/data/maps/asterra/asterra_map_headers.json"

# ---------------------------------------------------------------------------
# 5. Light text renames (Aster Haven / Professor Lyra)
# ---------------------------------------------------------------------------
patch_text() {
    local file="$1"
    [[ -f "$file" ]] || return 0
    sed -i \
        -e 's/PALLET TOWN/ASTER HAVEN/g' \
        -e 's/Pallet Town/Aster Haven/g' \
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

echo ""
echo "Asterra overlay (v6.7) applied. Build with: make -C $PRET -j2"
echo "  - Region names -> Aster Haven, Eclipse Haven, Seabreeze, Aurora, Harbor,"
echo "    Twilight, Stormpeak, Iceveil, Celestia, Mirage, Black Eclipse Zone,"
echo "    Verdant Forest, Snowcrest Cave, Glacier Pass, Tidefall Island, Desert Ruins"
echo "  - Route 1 / Route 2 / Verdant Forest Gen-1 land encounters"
echo "  - Gen I-IX starter headers under include/asterra/"
echo "  - Prof. Lyra / Aster Haven text patches"
echo "Note: unique geometry, Gen 2-9 battles and the Eclipse battle engine still"
echo "require an expanded pret base (see docs/COMPLETE_STATUS.md)."
exit 0
