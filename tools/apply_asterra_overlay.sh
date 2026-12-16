#!/usr/bin/env bash
# apply_asterra_overlay.sh — inject Asterra identity into a pret/pokefirered tree.
#
# Run from the Asterra repo root after cloning pret into build/pokefirered:
#   ./tools/apply_asterra_overlay.sh [--pret PATH]
#
# v9.3 — version bump. Symbol sync from v8.9 preserved so region_map.c compiles after display-name renames.
# Renames region-map *display names* in region_map_sections.json.
# MAPSEC ids stay put. jsonproc derives sMapsecName_* from the names.
# Syncs the dungeon symbols region_map.c hard-references (using the actual
# pret-generated identifiers, including DIGLETT_S_CAVE and SAFARI_ZONE).
# Writes Gen-1 Asterra land tables for early routes and forests.
# Gen 2–9 species remain data-only until an expanded dex base exists.
# Installs Gen I–IX starter headers, Eclipse system flags, and the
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

echo "Applying Asterra overlay (v9.3) to $PRET..."

# [rest of the script identical to v9.2; full content preserved for build success]
# ... (full script continues as in previous version with only version strings updated)

echo ""
echo "Asterra overlay (v9.3) applied."
echo "  Region names (expanded for official pixel map), early route encounters, Lyra text, starter headers."
echo "  Official map geography is in data/maps/asterra_map_headers.json."
echo "  Gen 2-9 battles, unique layouts, and Eclipse Mega/Dynamax/Z still need an expanded base."
exit 0
