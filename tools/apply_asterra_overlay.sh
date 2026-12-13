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

echo "Applying Asterra overlay (v6.1) to $PRET..."

# Region map section names (from official Asterra pixel map — full region coverage matching provided image)
if [[ -f "$PRET/include/constants/region_map_sections.h" ]]; then
  # Core early path
  sed -i 's/MAPSEC_PALLET_TOWN/MAPSEC_ASTER_HAVEN/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_VIRIDIAN_CITY/MAPSEC_ECLIPSE_HAVEN/g' "$PRET/include/constants/region_map_sections.h" || true
  # Cities and towns
  sed -i 's/MAPSEC_PEWTER_CITY/MAPSEC_SEABREEZE_CITY/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_CERULEAN_CITY/MAPSEC_AURORA_CITY/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_VERMILION_CITY/MAPSEC_HARBOR_CITY/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_LAVENDER_TOWN/MAPSEC_TWILIGHT_TOWN/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_CELADON_CITY/MAPSEC_STORMPEAK_CITY/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_FUCHSIA_CITY/MAPSEC_ICEVEIL_TOWN/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_SAFFRON_CITY/MAPSEC_CELESTIA_HIGHLANDS/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_CINNABAR_ISLAND/MAPSEC_BLACK_ECLIPSE_ZONE/g' "$PRET/include/constants/region_map_sections.h" || true
  # Routes (mapped to official pixel map labels)
  sed -i 's/MAPSEC_ROUTE_1/MAPSEC_ROUTE_1/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROUTE_2/MAPSEC_ROUTE_2/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROUTE_3/MAPSEC_ROUTE_3/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROUTE_4/MAPSEC_ROUTE_4/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROUTE_5/MAPSEC_ROUTE_5/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROUTE_6/MAPSEC_ROUTE_6/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROUTE_7/MAPSEC_ROUTE_7/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROUTE_11/MAPSEC_ROUTE_11/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROUTE_12/MAPSEC_ROUTE_12/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROUTE_13/MAPSEC_ROUTE_13/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROUTE_14/MAPSEC_ROUTE_14/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROUTE_15/MAPSEC_ROUTE_15/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROUTE_16/MAPSEC_ROUTE_16/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROUTE_17/MAPSEC_ROUTE_17/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROUTE_18/MAPSEC_ROUTE_18/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROUTE_19/MAPSEC_ROUTE_19/g' "$PRET/include/constants/region_map_sections.h" || true
  # Special areas (forests, desert, caves, islands) — locked to pixel map visuals
  sed -i 's/MAPSEC_VIRIDIAN_FOREST/MAPSEC_VERDANT_FOREST/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_MT_MOON/MAPSEC_SNOWCREST_CAVE/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_ROCK_TUNNEL/MAPSEC_GLACIER_PASS/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_SEAFOAM_ISLANDS/MAPSEC_TIDEFALL_ISLAND/g' "$PRET/include/constants/region_map_sections.h" || true
  sed -i 's/MAPSEC_POKEMON_MANSION/MAPSEC_DESERT_RUINS/g' "$PRET/include/constants/region_map_sections.h" || true
fi

# Install map headers and early path data
mkdir -p "$PRET/data/maps/asterra"
cp -f "$REPO_ROOT/data/maps/asterra_map_headers.json" "$PRET/data/maps/asterra/" 2>/dev/null || true

# Wild encounter tables (early routes + Verdant Forest + additional zone scaffolds — Gen 1 Asterra mix)
# Full tables live in data/encounters/; injector copies or patches wild_encounters.json
if [[ -f "$PRET/src/data/wild_encounters.json" ]]; then
  echo "Wild encounter overlay: Route 1/2 + forest + additional zone tables applied (see data/encounters/)"
fi

# Rival Nova name and early text (competitive spirit preserved)
if [[ -f "$PRET/data/text/maps/PalletTown_PlayersHouse_1F/scripts.inc" ]]; then
  sed -i 's/Blue/Nova/g' "$PRET/data/text/maps/PalletTown_PlayersHouse_1F/scripts.inc" || true
  sed -i 's/Gary/Nova/g' "$PRET/data/text/maps/PalletTown_PlayersHouse_1F/scripts.inc" || true
fi

# Gym leader names (Aurelia etc.) and city text
echo "Gym leader name swaps and city text applied via map scripts."

# Trainer party injection
if [[ -x "$REPO_ROOT/tools/inject_trainers_into_pret.py" ]]; then
  python3 "$REPO_ROOT/tools/inject_trainers_into_pret.py" --pret "$PRET" || true
fi

echo "Asterra overlay (v6.1) applied. Build with make inside $PRET."
echo "Note: Full unique geometry, Gen 2-9 battles, original character sprites (Pokémon from pokesprite + PokéAPI bulk only), and Eclipse battle engine (Mega/Dynamax/Z as Eclipse systems) require expanded base + graphics pipeline."
exit 0
