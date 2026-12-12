#!/usr/bin/env python3
"""Generate playable layout definitions for the full Asterra region."""
import json
from pathlib import Path

SIZES = {
    "town": (32, 24), "city": (40, 32), "route": (48, 24), "forest": (44, 36),
    "marsh": (42, 32), "desert": (48, 32), "ruins": (32, 32), "cave": (36, 30),
    "mountain": (40, 32), "island": (28, 24), "endgame": (48, 40),
}
INDOOR_SIZE = (20, 14)
GYM_SIZE = (24, 18)

def conn_edge(direction, w, h):
    cx, cy = w // 2, h // 2
    return {
        "north": {"x": cx, "y": 1}, "south": {"x": cx, "y": h - 2},
        "west": {"x": 1, "y": cy}, "east": {"x": w - 2, "y": cy},
    }.get(direction, {"x": cx, "y": cy})

def opposite(d):
    return {"north": "south", "south": "north", "west": "east", "east": "west"}.get(d, d)

def outdoor_layout(mid, m):
    mtype = m.get("type", "route")
    name = m.get("name", mid)
    w, h = SIZES.get(mtype, (32, 24))
    conns = m.get("connections") or []
    cx, cy = w // 2, h // 2
    warps = []
    for c in conns:
        d = c.get("direction")
        edge = conn_edge(d, w, h)
        warps.append({
            "id": f"conn_{d}", "kind": "map_connection",
            "x": edge["x"], "y": edge["y"],
            "target_map": c.get("target"), "target_direction": opposite(d),
            "offset": c.get("offset", 0),
        })
    landmarks, indoor_links = [], []
    if mtype in ("town", "city"):
        landmarks += [
            {"id": "pokecenter", "x": cx - 8, "y": cy - 6, "w": 5, "h": 4},
            {"id": "mart", "x": cx + 4, "y": cy - 6, "w": 5, "h": 4},
        ]
        indoor_links += [
            {"id": "warp_pokecenter", "kind": "door", "x": cx - 6, "y": cy - 3,
             "target_map": f"{mid}_POKECENTER", "target_x": 9, "target_y": 12},
            {"id": "warp_mart", "kind": "door", "x": cx + 6, "y": cy - 3,
             "target_map": f"{mid}_MART", "target_x": 9, "target_y": 12},
        ]
    spawn = {"x": cx, "y": cy}
    if mid == "MAP_ASTER_HAVEN":
        landmarks += [
            {"id": "player_home", "x": 6, "y": 14, "w": 5, "h": 4},
            {"id": "nova_home", "x": 14, "y": 14, "w": 5, "h": 4},
            {"id": "lyra_lab", "x": 22, "y": 10, "w": 7, "h": 5},
        ]
        indoor_links += [
            {"id": "warp_player_home", "kind": "door", "x": 8, "y": 17,
             "target_map": "MAP_ASTER_HAVEN_PLAYER_HOME", "target_x": 9, "target_y": 12},
            {"id": "warp_nova_home", "kind": "door", "x": 16, "y": 17,
             "target_map": "MAP_ASTER_HAVEN_NOVA_HOME", "target_x": 9, "target_y": 12},
            {"id": "warp_lyra_lab", "kind": "door", "x": 25, "y": 14,
             "target_map": "MAP_ASTER_HAVEN_LYRA_LAB", "target_x": 12, "target_y": 13},
        ]
        spawn = {"x": 8, "y": 16}
    gym_parents = {
        "MAP_ECLIPSE_HAVEN": "MAP_ECLIPSE_HAVEN_GYM",
        "MAP_SEABREEZE_CITY": "MAP_SEABREEZE_CITY_GYM",
        "MAP_CELESTIA_HIGHLANDS": "MAP_CELESTIA_HIGHLANDS_GYM",
        "MAP_HARBOR_CITY": "MAP_HARBOR_CITY_GYM",
        "MAP_ICEVEIL_TOWN": "MAP_ICEVEIL_TOWN_GYM",
        "MAP_STORMPEAK_CITY": "MAP_STORMPEAK_CITY_GYM",
        "MAP_TWILIGHT_TOWN": "MAP_TWILIGHT_TOWN_GYM",
        "MAP_AURORA_CITY": "MAP_AURORA_CITY_GYM",
    }
    if mid in gym_parents:
        landmarks.append({"id": "gym", "x": cx - 4, "y": cy + 4, "w": 8, "h": 6})
        indoor_links.append({
            "id": "warp_gym", "kind": "door", "x": cx, "y": cy + 9,
            "target_map": gym_parents[mid], "target_x": 11, "target_y": 16,
        })
    if mid == "MAP_BLACK_ECLIPSE_ZONE":
        landmarks.append({"id": "eclipse_citadel", "x": cx - 8, "y": cy - 8, "w": 16, "h": 14})
    tileset = {
        "town": "town_general", "city": "city_general", "route": "route_general",
        "forest": "forest", "marsh": "marsh", "desert": "desert", "ruins": "ruins_cave",
        "cave": "ice_cave", "mountain": "mountain", "island": "island", "endgame": "eclipse_core",
    }.get(mtype, "generic")
    return {
        "id": mid, "name": name, "type": mtype, "zone": m.get("zone"),
        "geometry": "asterra_unique", "playable": True,
        "width": w, "height": h, "tileset": tileset, "spawn": spawn,
        "warps": warps + indoor_links, "landmarks": landmarks,
        "connections": conns, "priority": m.get("priority"),
    }

def indoor_room(map_id, name, kind, parent):
    w, h = INDOOR_SIZE
    return {
        "id": map_id, "name": name, "type": "indoor", "kind": kind, "parent": parent,
        "geometry": "asterra_unique", "playable": True, "width": w, "height": h,
        "tileset": "indoor_general", "spawn": {"x": w // 2, "y": h - 3},
        "warps": [{"id": "exit", "kind": "door", "x": w // 2, "y": h - 2,
                   "target_map": parent, "target_x": 10, "target_y": 12}],
    }

def gym_layout(map_id, leader, badge, parent, theme):
    w, h = GYM_SIZE
    return {
        "id": map_id, "name": f"{leader}'s Gym", "type": "indoor", "kind": "gym",
        "leader": leader, "badge": badge, "theme": theme, "parent": parent,
        "geometry": "asterra_unique", "playable": True, "width": w, "height": h,
        "tileset": "gym_interior", "spawn": {"x": w // 2, "y": h - 3},
        "warps": [{"id": "exit", "kind": "door", "x": w // 2, "y": h - 2,
                   "target_map": parent, "target_x": 20, "target_y": 20}],
        "landmarks": [
            {"id": "leader_platform", "x": w // 2 - 2, "y": 3, "w": 5, "h": 3},
            {"id": "trainer_path", "x": w // 2, "y": 6, "w": 1, "h": 8},
        ],
    }

def main():
    headers = json.loads(Path("data/maps/asterra_map_headers.json").read_text())
    outdoor = {mid: outdoor_layout(mid, m) for mid, m in headers["maps"].items()}
    for mid, layout in outdoor.items():
        for w in layout["warps"]:
            if w.get("kind") != "map_connection":
                continue
            target = w.get("target_map")
            if target not in outdoor:
                continue
            tdir = w.get("target_direction")
            for tw in outdoor[target]["warps"]:
                if tw.get("kind") == "map_connection" and tw.get("id") == f"conn_{tdir}":
                    w["target_x"], w["target_y"] = tw["x"], tw["y"]
                    break
    indoors = {}
    indoors["MAP_ASTER_HAVEN_PLAYER_HOME"] = indoor_room(
        "MAP_ASTER_HAVEN_PLAYER_HOME", "Player's Home", "home", "MAP_ASTER_HAVEN")
    indoors["MAP_ASTER_HAVEN_NOVA_HOME"] = indoor_room(
        "MAP_ASTER_HAVEN_NOVA_HOME", "Nova's House", "home", "MAP_ASTER_HAVEN")
    lab = indoor_room("MAP_ASTER_HAVEN_LYRA_LAB", "Professor Lyra's Lab", "lab", "MAP_ASTER_HAVEN")
    lab.update({"width": 24, "height": 16, "spawn": {"x": 12, "y": 13},
                "landmarks": [{"id": "starter_table", "x": 10, "y": 6, "w": 6, "h": 3}]})
    lab["warps"][0].update({"x": 12, "y": 14, "target_x": 25, "target_y": 14})
    indoors["MAP_ASTER_HAVEN_LYRA_LAB"] = lab
    for mid, layout in outdoor.items():
        if layout["type"] not in ("town", "city"):
            continue
        pc = indoor_room(f"{mid}_POKECENTER", f"{layout['name']} Pokémon Center", "pokecenter", mid)
        mart = indoor_room(f"{mid}_MART", f"{layout['name']} Poké Mart", "mart", mid)
        for w in layout["warps"]:
            if w.get("target_map") == pc["id"]:
                pc["warps"][0].update({"target_x": w["x"], "target_y": w["y"] + 1})
            if w.get("target_map") == mart["id"]:
                mart["warps"][0].update({"target_x": w["x"], "target_y": w["y"] + 1})
        indoors[pc["id"]], indoors[mart["id"]] = pc, mart
    for gid, leader, badge, parent, theme in [
        ("MAP_ECLIPSE_HAVEN_GYM", "Aurelia", "Tide Badge", "MAP_ECLIPSE_HAVEN", "Water"),
        ("MAP_SEABREEZE_CITY_GYM", "Maren", "Gale Badge", "MAP_SEABREEZE_CITY", "Flying"),
        ("MAP_CELESTIA_HIGHLANDS_GYM", "Solene", "Astral Badge", "MAP_CELESTIA_HIGHLANDS", "Psychic"),
        ("MAP_HARBOR_CITY_GYM", "Kael", "Anchor Badge", "MAP_HARBOR_CITY", "Steel"),
        ("MAP_ICEVEIL_TOWN_GYM", "Frost", "Glacier Badge", "MAP_ICEVEIL_TOWN", "Ice"),
        ("MAP_STORMPEAK_CITY_GYM", "Vesper", "Tempest Badge", "MAP_STORMPEAK_CITY", "Electric"),
        ("MAP_TWILIGHT_TOWN_GYM", "Liora", "Dusk Badge", "MAP_TWILIGHT_TOWN", "Dark"),
        ("MAP_AURORA_CITY_GYM", "Helios", "Dawn Badge", "MAP_AURORA_CITY", "Fire"),
    ]:
        indoors[gid] = gym_layout(gid, leader, badge, parent, theme)
    heal = [{"map": f"{mid}_POKECENTER", "outdoor": mid, "kind": "pokecenter"}
            for mid, layout in outdoor.items() if layout["type"] in ("town", "city")]
    out = {
        "version": "4.2-playable", "geometry_policy": "asterra_unique",
        "starting_map": "MAP_ASTER_HAVEN", "starting_spawn": outdoor["MAP_ASTER_HAVEN"]["spawn"],
        "outdoor_map_count": len(outdoor), "indoor_map_count": len(indoors),
        "total_maps": len(outdoor) + len(indoors), "heal_locations": heal,
        "outdoor": outdoor, "indoor": indoors,
    }
    Path("data/maps/playable_layouts.json").write_text(json.dumps(out, indent=2) + "\n")
    print(f"Wrote playable_layouts.json ({out['total_maps']} maps)")

if __name__ == "__main__":
    main()
