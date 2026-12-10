# Asterra Map Data

This directory holds the canonical, data-driven definition of the Asterra region.

## Files

- `asterra_map_headers.json` — primary map header definitions, connections, ecological zones, and recommended progression order. Derived from the official Asterra Region pixel map.

## Usage

The JSON is intentionally lean and framework-agnostic. It is intended to feed:

1. Documentation and design reviews.
2. Pret/pokefirered stub generators (see `tools/`).
3. Overlay scripts that inject map names, connections and basic events into a FireRed source tree.

Do not commit full pret map layout binaries or copyrighted assets here. Layouts, tilesets and event scripts are produced during the ROM integration phase.

## Naming

Map symbols use the `MAP_` prefix (e.g. `MAP_ASTER_HAVEN`). These are design-time identifiers; numeric map IDs and layout linkages are assigned when the pret source tree is present.
