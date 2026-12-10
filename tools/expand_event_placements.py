#!/usr/bin/env python3
"""
Expand event placements for all Asterra maps based on headers and progression.
Generates fuller NPC/trainer/warp coordinates for map building and overlay.
"""
import json
from pathlib import Path

def expand_placements(headers_path="data/maps/asterra_map_headers.json",
                      output_path="data/maps/event_placements_expanded.json"):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(headers_path) as f:
        headers = json.load(f)

    placements = {}
    for m in headers.get("maps", []):
        mid = m["id"].lower()
        mtype = m.get("type", "route")
        entry = {"type": mtype, "npcs": [], "trainers": [], "warps": [], "notes": m.get("notes", "")}

        # Sample placements by type
        if mtype == "town":
            entry["npcs"].append({"id": f"{mid}_npc_1", "x": 12, "y": 10, "script": "town_greet"})
            entry["warps"].append({"to": "pokecenter", "x": 5, "y": 5})
            if "GYM" in str(m.get("connections", [])):
                entry["npcs"].append({"id": f"{mid}_gym_leader", "x": 15, "y": 8, "script": "gym_battle"})
        elif mtype == "route":
            entry["trainers"].append({"id": f"{mid}_trainer_1", "x": 10, "y": 8, "level_range": "early"})
            entry["encounters"] = m.get("encounters")
        elif mtype in ("dungeon", "endgame"):
            entry["npcs"].append({"id": "umbra_event", "x": 15, "y": 15, "script": "umbra_confrontation"})
        elif mtype == "league":
            entry["elite_four"] = [{"id": "e4_1", "x": 8, "y": 5}, {"id": "e4_2", "x": 12, "y": 5}]

        placements[mid] = entry

    with open(output_path, "w") as f:
        json.dump({"source": "asterra_map_headers", "placements": placements}, f, indent=2)
    print(f"Expanded event placements for {len(placements)} maps at {output_path}")

if __name__ == "__main__":
    expand_placements()
