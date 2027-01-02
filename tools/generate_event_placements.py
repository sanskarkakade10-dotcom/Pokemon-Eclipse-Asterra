#!/usr/bin/env python3
"""
Generate event placements (NPCs, trainers, warps, story hooks) for all Asterra maps.
Works with the dict-schema asterra_map_headers.json used from v2.5+.
"""
import json
from pathlib import Path

def generate_placements(
    headers_path="data/maps/asterra_map_headers.json",
    output_path="data/maps/event_placements.json",
):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(headers_path, encoding="utf-8") as f:
        headers = json.load(f)

    maps_obj = headers.get("maps", {})
    if isinstance(maps_obj, list):
        items = [(m.get("id"), m) for m in maps_obj]
    else:
        items = list(maps_obj.items())

    placements = {}
    for mid, m in items:
        mtype = m.get("type", "route")
        name = m.get("name", mid)
        zone = m.get("zone", "")
        entry = {
            "map": mid,
            "name": name,
            "type": mtype,
            "zone": zone,
            "npcs": [],
            "trainers": [],
            "warps": [],
            "story_hooks": [],
            "notes": [],
        }

        # --- Key story locations ---
        if mid == "MAP_ASTER_HAVEN":
            entry["npcs"] = [
                {"id": "player_mom", "x": 8, "y": 6, "script": "mom_intro"},
                {"id": "prof_lyra", "x": 14, "y": 10, "script": "lyra_lab_intro"},
                {"id": "nova_home", "x": 18, "y": 8, "script": "nova_first_meet"},
            ]
            entry["warps"] = [
                {"id": "lab_door", "x": 14, "y": 9, "target": "MAP_ASTER_HAVEN_LAB"},
                {"id": "route1_exit", "x": 24, "y": 10, "target": "MAP_ROUTE1"},
            ]
            entry["story_hooks"] = ["starter_selection", "nova_rival_intro", "eclipse_hint"]
            entry["notes"].append("Starting town. Nova is competitive, not supportive.")

        elif mid == "MAP_ROUTE1":
            entry["trainers"] = [
                {"id": "youngster_route1", "x": 12, "y": 8, "level": 4, "team": "early"},
                {"id": "lass_route1", "x": 22, "y": 12, "level": 5, "team": "early"},
            ]
            entry["npcs"] = [
                {"id": "umbra_scout_hint", "x": 30, "y": 9, "script": "umbra_foreshadow", "optional": True},
            ]
            entry["warps"] = [
                {"id": "to_haven", "x": 1, "y": 10, "target": "MAP_ASTER_HAVEN"},
                {"id": "to_eclipse", "x": 39, "y": 10, "target": "MAP_ECLIPSE_HAVEN"},
            ]
            entry["story_hooks"] = ["first_umbra_hint", "eclipse_environmental_clue"]

        elif mid == "MAP_ECLIPSE_HAVEN":
            entry["npcs"] = [
                {"id": "gym_guide", "x": 16, "y": 12, "script": "gym1_info"},
                {"id": "market_npc", "x": 8, "y": 14, "script": "shop_hint"},
            ]
            entry["trainers"] = []
            entry["warps"] = [
                {"id": "gym1_door", "x": 20, "y": 8, "target": "MAP_ECLIPSE_HAVEN_GYM"},
                {"id": "to_route1", "x": 2, "y": 12, "target": "MAP_ROUTE1"},
                {"id": "to_route2", "x": 28, "y": 12, "target": "MAP_ROUTE2"},
                {"id": "to_route12", "x": 15, "y": 2, "target": "MAP_ROUTE12"},
            ]
            entry["story_hooks"] = ["gym1_challenge", "nova_post_gym_rivalry"]
            entry["notes"].append("First major hub and Gym 1.")

        elif mid == "MAP_CELESTIA_HIGHLANDS":
            entry["npcs"] = [
                {"id": "temple_keeper", "x": 15, "y": 10, "script": "eclipse_lore_mid"},
            ]
            entry["warps"] = [
                {"id": "to_route12", "x": 15, "y": 22, "target": "MAP_ROUTE12"},
                {"id": "to_glacier", "x": 15, "y": 2, "target": "MAP_GLACIER_PASS"},
                {"id": "to_route17", "x": 28, "y": 12, "target": "MAP_ROUTE17"},
            ]
            entry["story_hooks"] = ["midgame_eclipse_revelation"]

        elif mid == "MAP_BLACK_ECLIPSE_ZONE":
            entry["npcs"] = [
                {"id": "umbra_leader", "x": 20, "y": 16, "script": "umbra_final_confrontation"},
            ]
            entry["trainers"] = [
                {"id": "umbra_elite_1", "x": 12, "y": 12, "level": 50},
                {"id": "umbra_elite_2", "x": 28, "y": 12, "level": 50},
            ]
            entry["warps"] = [
                {"id": "from_route16", "x": 2, "y": 16, "target": "MAP_ROUTE16"},
            ]
            entry["story_hooks"] = ["black_eclipse_climax", "legendary_encounter_slot"]
            entry["notes"].append("Endgame. Mega / Dynamax / Z-Move systems available.")

        elif mid == "MAP_DESERT_RUINS":
            entry["npcs"] = [
                {"id": "ruin_scholar", "x": 14, "y": 14, "script": "ancient_eclipse_lore"},
            ]
            entry["story_hooks"] = ["eclipse_artifact_clue"]

        elif mid == "MAP_GLACIER_PASS":
            entry["trainers"] = [
                {"id": "hiker_glacier", "x": 18, "y": 12, "level": 28},
            ]
            entry["warps"] = [
                {"id": "to_iceveil", "x": 2, "y": 14, "target": "MAP_ICEVEIL_TOWN"},
                {"id": "to_celestia", "x": 18, "y": 26, "target": "MAP_CELESTIA_HIGHLANDS"},
                {"id": "to_stormpeak", "x": 34, "y": 14, "target": "MAP_STORMPEAK_CITY"},
                {"id": "to_snowcrest", "x": 18, "y": 2, "target": "MAP_SNOWCREST_CAVE"},
            ]

        else:
            # Generic by type
            if mtype in ("town", "city"):
                entry["npcs"].append(
                    {"id": f"{mid.lower()}_resident", "x": 12, "y": 10, "script": "generic_town"}
                )
                entry["warps"].append(
                    {"id": "pokecenter", "x": 6, "y": 6, "target": f"{mid}_POKECENTER"}
                )
            elif mtype == "route":
                entry["trainers"].append(
                    {"id": f"{mid.lower()}_trainer_1", "x": 15, "y": 10, "level": "scale"}
                )
            elif mtype in ("forest", "marsh", "desert", "mountain", "cave"):
                entry["notes"].append("Wild encounters defined separately; add trainers as needed.")

        # Propagate header connections as warp hints when not already set
        for conn in m.get("connections", []):
            direction = conn.get("direction")
            target = conn.get("target")
            if target and not any(w.get("target") == target for w in entry["warps"]):
                entry["warps"].append(
                    {
                        "id": f"conn_{direction}",
                        "direction": direction,
                        "target": target,
                        "offset": conn.get("offset", 0),
                        "provisional": True,
                    }
                )

        placements[mid] = entry

    out = {
        "version": "2.8",
        "source": "asterra_map_headers.json",
        "description": "Event placements (NPCs, trainers, warps, story hooks) for Asterra maps.",
        "map_count": len(placements),
        "placements": placements,
    }
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
        f.write("\n")
    print(f"Event placements generated for {len(placements)} maps -> {output_path}")

if __name__ == "__main__":
    generate_placements()
