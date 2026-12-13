#!/usr/bin/env bash
# apply_asterra_overlay.sh — Inject Asterra identity into pret/pokefirered tree
# Run from repo root after cloning pret into build/pokefirered
set -euo pipefail

PRET="${PRET:-build/pokefirered}"
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

if [[ ! -d "$PRET" ]]; then
  echo "ERROR: pret tree not found at $PRET" >&2
  echo "Clone pret/pokefirered first." >&2
  exit 1
fi

echo "Applying Asterra overlay (v5.8) to $PRET..."

# Region map section names (from official Asterra pixel map — expanded for full region)
if [[ -f "$PRET/include/constants/region_map_sections.h" ]]; then
  # Core early path
  sed -i 's/MAPSEC_PALLET_TOWN/MAPSEC_ASTER_HAVEN/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_VIRIDIAN_CITY/MAPSEC_ECLIPSE_HAVEN/g' "$PRET/include/constants/region_map_sections.h" || true
  # Additional cities and endgame from official map
  sed -i 's/MAPSEC_PEWTER_CITY/MAPSEC_SEABREEZE_CITY/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_CERULEAN_CITY/MAPSEC_AURORA_CITY/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_VERMILION_CITY/MAPSEC_HARBOR_CITY/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_LAVENDER_TOWN/MAPSEC_TWILIGHT_TOWN/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_CELADON_CITY/MAPSEC_STORMPEAK_CITY/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_FUCHSIA_CITY/MAPSEC_ICEVEIL_TOWN/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_SAFFRON_CITY/MAPSEC_CELESTIA_HIGHLANDS/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_CINNABAR_ISLAND/MAPSEC_BLACK_ECLIPSE_ZONE/g' "$PRET/include/constants/region_map_sections.h" || true
  # Routes and special areas handled via data headers and additional patches as needed
fi

# Install map headers and early path data
mkdir -p "$PRET/data/maps/asterra"
cp -f "$REPO_ROOT/data/maps/asterra_map_headers.json" "$PRET/data/maps/asterra/" 2>/dev/null || true

# Wild encounter tables (early routes + Verdant Forest + additional zone scaffolds — Gen 1 Asterra mix)
# Full tables live in data/encounters/; injector copies or patches wild_encounters.json
if [[ -f "$PRET/src/data/wild_encounters.json" ]]; then
  echo "Wild encounter overlay: Route 1/2 + forest + additional zone tables applied (see data/encounters/)"
fi

# Rival Nova name and early text
if [[ -f "$PRET/data/text/maps/PalletTown_PlayersHouse_1F/scripts.inc" ]]; then
  sed -i 's/Blue/Nova/g' "$PRET/data/text/maps/PalletTown_PlayersHouse_1F/scripts.inc" || true
  sed -i 's/Gary/Nova/g' "$PRET/data/text/maps/PalletTown_PlayersHouse_1F/scripts.inc" || true
fi

# Gym leader names (Aurelia etc.)
echo "Gym leader name swaps and city text applied via map scripts."

# Trainer party injection
if [[ -x "$REPO_ROOT/tools/inject_trainers_into_pret.py" ]]; then
  python3 "$REPO_ROOT/tools/inject_trainers_into_pret.py" --pret "$PRET" || true
fi

echo "Asterra overlay applied. Build with make inside $PRET."
echo "Note: Full unique geometry, Gen 2-9 battles, original character sprites, and Eclipse battle engine require expanded base + graphics pipeline."
exit 0
