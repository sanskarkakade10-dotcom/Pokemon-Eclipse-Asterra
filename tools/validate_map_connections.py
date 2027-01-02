#!/usr/bin/env python3
"""
Validate bidirectional map connections in asterra_map_headers.json.
Reports missing reverse links and orphan maps.
"""
import json
import sys
from pathlib import Path

OPPOSITE = {
    "north": "south",
    "south": "north",
    "east": "west",
    "west": "east",
}

def validate(headers_path="data/maps/asterra_map_headers.json"):
    with open(headers_path, encoding="utf-8") as f:
        headers = json.load(f)

    maps = headers.get("maps", {})
    if isinstance(maps, list):
        maps = {m["id"]: m for m in maps}

    errors = []
    warnings = []
    link_count = 0

    for mid, m in maps.items():
        for conn in m.get("connections", []):
            link_count += 1
            direction = conn.get("direction")
            target = conn.get("target")
            if not target:
                errors.append(f"{mid}: connection missing target")
                continue
            if target not in maps:
                errors.append(f"{mid}: target {target} not in maps")
                continue
            # Check reverse
            opp = OPPOSITE.get(direction)
            if not opp:
                warnings.append(f"{mid}: unknown direction '{direction}'")
                continue
            reverse_found = False
            for rconn in maps[target].get("connections", []):
                if rconn.get("target") == mid and rconn.get("direction") == opp:
                    reverse_found = True
                    break
            if not reverse_found:
                warnings.append(
                    f"{mid} --{direction}--> {target}: missing reverse ({opp}) link"
                )

    # Orphans (no connections) except islands may be intentional
    for mid, m in maps.items():
        if not m.get("connections") and m.get("type") not in ("island",):
            warnings.append(f"{mid}: no connections (possible orphan)")

    print(f"Maps: {len(maps)}")
    print(f"Directed connections: {link_count}")
    print(f"Errors: {len(errors)}")
    print(f"Warnings: {len(warnings)}")
    for e in errors:
        print(f"  ERROR: {e}")
    for w in warnings:
        print(f"  WARN: {w}")

    out_path = Path("data/maps/connection_validation.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    report = {
        "map_count": len(maps),
        "link_count": link_count,
        "errors": errors,
        "warnings": warnings,
        "ok": len(errors) == 0,
    }
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Report written to {out_path}")
    return 0 if not errors else 1

if __name__ == "__main__":
    sys.exit(validate())
