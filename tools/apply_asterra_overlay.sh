#!/usr/bin/env bash
# Asterra overlay installer — bridges this repository into a pret/pokefirered
# checkout used by the GBA build workflow.
#
# Current scope (v0.2 foundation):
#   - Install multi-generation starter data headers
#   - Install rival counter-selection helpers
#
# Gameplay scripts, map layouts and full event integration remain separate
# until the complete FireRed source tree is present in the build workspace.
#
# Exit codes:
#   0  success
#   1  missing FireRed source tree or required source files
#   2  copy/install failure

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

if [[ ! -f "${SRC_STARTER}/starter_sets.h" ]]; then
    die 1 "Missing ${SRC_STARTER}/starter_sets.h"
fi

if [[ ! -f "${SRC_STARTER}/rival_logic.h" ]]; then
    die 1 "Missing ${SRC_STARTER}/rival_logic.h"
fi

mkdir -p "${BUILD_DIR}/include/asterra" || die 2 "Failed to create include/asterra"

cp "${SRC_STARTER}/starter_sets.h" "${BUILD_DIR}/include/asterra/starter_sets.h" \
    || die 2 "Failed to install starter_sets.h"
cp "${SRC_STARTER}/rival_logic.h"  "${BUILD_DIR}/include/asterra/rival_logic.h"  \
    || die 2 "Failed to install rival_logic.h"

echo "Asterra v0.2 starter data overlay installed."
echo "  -> ${BUILD_DIR}/include/asterra/starter_sets.h"
echo "  -> ${BUILD_DIR}/include/asterra/rival_logic.h"
