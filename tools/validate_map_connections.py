#!/usr/bin/env python3
"""
Validate bidirectional map connections from asterra_map_headers.json.
Reports missing reverse connections and inconsistent links.
"""
import json
from pathlib import Path
from collections import defaultdict

def validate_connections(headers_path="data/maps/asterra_map_headers.json"):
    with open(headers_path) as f:
        data = json.load(f)

    maps = {m["id"]: m for m in data.get("maps", [])}
    issues = []
    graph = defaultdict(set)

    for mid, m in maps.items():
        for conn in m.get("connections", []):
            graph[mid].add(conn)
            if conn not in maps:
                issues.append(f"Unknown connection target: {mid} -> {conn}")
            else:
                # Check reverse
                reverse = maps[conn].get("connections", [])
                if mid not in reverse:
                    issues.append(f"Missing reverse connection: {conn} should link back to {mid}")

    print(f"Validated {len(maps)} maps.")
    if not issues:
        print("All connections are bidirectional and valid.")
    else:
        print(f"Found {len(issues)} issues:")
        for issue in issues:
            print(f"  - {issue}")

    return issues

if __name__ == "__main__":
    validate_connections()
