#!/usr/bin/env python3
"""
Generate map layout stubs and blockmap notes from Asterra map headers.
Produces pret-compatible layout comments and JSON summaries for map integration.
"""
import json
import os
from pathlib import Path

def generate_layouts(map_headers_path="data/maps/asterra_map_headers_expanded.json", output_dir="data/maps/generated_layouts"):
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    with open(map_headers_path) as f:
        headers = json.load(f)

    summary = {"maps": []}
    for map_entry in headers.get("maps", []):
        name = map_entry.get("name", "unknown")
        layout = {
            "name": name,
            "width": map_entry.get("width", 20),
            "height": map_entry.get("height", 20),
            "connections": map_entry.get("connections", []),
            "notes": f"Placeholder blockmap for {name}. Use pret map editor or generate tiles from tileset stubs.",
            "tileset": map_entry.get("tileset", "general")
        }
        summary["maps"].append(layout)
        # Write individual stub
        stub_path = Path(output_dir) / f"{name.lower().replace(' ', '_')}_layout.json"
        with open(stub_path, "w") as out:
            json.dump(layout, out, indent=2)
        print(f"Generated layout stub for {name}")

    with open(Path(output_dir) / "layouts_summary.json", "w") as sumf:
        json.dump(summary, sumf, indent=2)
    print(f"Map layout generation complete. Output in {output_dir}")

if __name__ == "__main__":
    generate_layouts()
