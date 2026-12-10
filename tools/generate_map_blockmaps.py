#!/usr/bin/env python3
"""
Generate sample blockmap layouts and event placement notes for Asterra maps.
Produces JSON of tile grids and object positions for key maps to guide pret map editor or overlay.
"""
import json
from pathlib import Path

def generate_blockmaps(output_path="data/maps/sample_blockmaps.json"):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    maps = {
        "aster_haven": {
            "width": 20,
            "height": 20,
            "tileset": "aster_haven_town",
            "sample_grid": [[1]*20 for _ in range(20)],
            "notes": "Town square with lab, house, and route exits. Place player spawn at center."
        },
        "route_1": {
            "width": 30,
            "height": 15,
            "tileset": "route_general",
            "sample_grid": [[2]*30 for _ in range(15)],
            "notes": "Path with grass patches and early trainers."
        },
        "eclipse_ruins": {
            "width": 25,
            "height": 25,
            "tileset": "eclipse_ruins",
            "sample_grid": [[3]*25 for _ in range(25)],
            "notes": "Indoor ruin with artifact chamber and Umbra event."
        }
    }
    with open(output_path, "w") as f:
        json.dump(maps, f, indent=2)
    print(f"Sample blockmaps generated at {output_path}")

if __name__ == "__main__":
    generate_blockmaps()
