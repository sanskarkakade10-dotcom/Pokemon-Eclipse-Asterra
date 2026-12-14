#!/usr/bin/env python3
"""Generate pret map registration catalog from asterra_map_headers.json."""
import json
from pathlib import Path

KANTO_OVERLAY = {
    "MAP_ASTER_HAVEN": "MAP_PALLET_TOWN", "MAP_ROUTE1": "MAP_ROUTE1",
    "MAP_ECLIPSE_HAVEN": "MAP_VIRIDIAN_CITY", "MAP_VERDANT_FOREST": "MAP_VIRIDIAN_FOREST",
    "MAP_SEABREEZE_CITY": "MAP_PEWTER_CITY", "MAP_HARBOR_CITY": "MAP_CERULEAN_CITY",
    "MAP_TWILIGHT_TOWN": "MAP_LAVENDER_TOWN", "MAP_STORMPEAK_CITY": "MAP_VERMILION_CITY",
    "MAP_CELESTIA_HIGHLANDS": "MAP_CELADON_CITY", "MAP_MIRAGE_TOWN": "MAP_FUCHSIA_CITY",
    "MAP_AURORA_CITY": "MAP_SAFFRON_CITY", "MAP_TIDEFALL_ISLAND": "MAP_CINNABAR_ISLAND",
    "MAP_BLACK_ECLIPSE_ZONE": "MAP_INDIGO_PLATEAU",
    "MAP_ROUTE2": "MAP_ROUTE2", "MAP_ROUTE3": "MAP_ROUTE3", "MAP_ROUTE4": "MAP_ROUTE4",
    "MAP_ROUTE5": "MAP_ROUTE5", "MAP_ROUTE6": "MAP_ROUTE6", "MAP_ROUTE7": "MAP_ROUTE7",
    "MAP_ROUTE11": "MAP_ROUTE11", "MAP_ROUTE12": "MAP_ROUTE12", "MAP_ROUTE13": "MAP_ROUTE13",
    "MAP_ROUTE14": "MAP_ROUTE14", "MAP_ROUTE15": "MAP_ROUTE15", "MAP_ROUTE16": "MAP_ROUTE16",
    "MAP_ROUTE17": "MAP_ROUTE17", "MAP_ROUTE18": "MAP_ROUTE18", "MAP_ROUTE19": "MAP_ROUTE19",
}
SIZES = {
    "town": (32, 24), "city": (40, 32), "route": (48, 24), "forest": (44, 36),
    "marsh": (42, 32), "desert": (48, 32), "ruins": (32, 32), "cave": (36, 30),
    "mountain": (40, 32), "island": (28, 24), "endgame": (48, 40),
}
MUST_NEW = {
    "MAP_CRYSTALWOOD_FOREST", "MAP_SUNSPIRE_DESERT", "MAP_DESERT_RUINS",
    "MAP_EMERALD_GROVE", "MAP_AZURE_MARSHES", "MAP_DUSKWOOD", "MAP_ICEVEIL_TOWN",
    "MAP_GLACIER_PASS", "MAP_SNOWCREST_CAVE", "MAP_FROSTPEAK_MOUNTAINS", "MAP_MISTRAL_ISLE",
}

def main():
    headers = json.loads(Path("data/maps/asterra_map_headers.json").read_text())
    outdoor, indoor = {}, {}
    for mid, m in headers["maps"].items():
        mtype = m.get("type", "route")
        w, h = SIZES.get(mtype, (32, 24))
        mode = "expand_new" if mid in MUST_NEW or mid not in KANTO_OVERLAY else "transition_overlay_then_expand"
        outdoor[mid] = {
            "name": m.get("name"), "type": mtype, "w": w, "h": h, "mode": mode,
            "legacy": KANTO_OVERLAY.get(mid), "layout": mid.replace("MAP_", "LAYOUT_"),
            "priority": m.get("priority"), "mapsec_label": (m.get("name") or mid).upper(),
        }
        if mtype in ("town", "city"):
            for suffix, kind, label in [
                ("_POKECENTER", "pokecenter", "Pokémon Center"),
                ("_MART", "mart", "Poké Mart"),
            ]:
                iid = mid + suffix
                indoor[iid] = {
                    "name": f"{m.get('name')} {label}", "kind": kind, "parent": mid,
                    "w": 20, "h": 14, "mode": "expand_new", "layout": iid.replace("MAP_", "LAYOUT_"),
                }
    for iid, name, kind, parent, w, h in [
        ("MAP_ASTER_HAVEN_PLAYER_HOME", "Player's Home", "home", "MAP_ASTER_HAVEN", 20, 14),
        ("MAP_ASTER_HAVEN_NOVA_HOME", "Nova's House", "home", "MAP_ASTER_HAVEN", 20, 14),
        ("MAP_ASTER_HAVEN_LYRA_LAB", "Professor Lyra's Lab", "lab", "MAP_ASTER_HAVEN", 24, 16),
    ]:
        indoor[iid] = {"name": name, "kind": kind, "parent": parent, "w": w, "h": h,
                       "mode": "expand_new", "layout": iid.replace("MAP_", "LAYOUT_")}
    for iid, name, parent, leader, badge in [
        ("MAP_ECLIPSE_HAVEN_GYM", "Aurelia's Gym", "MAP_ECLIPSE_HAVEN", "Aurelia", "Tide Badge"),
        ("MAP_SEABREEZE_CITY_GYM", "Maren's Gym", "MAP_SEABREEZE_CITY", "Maren", "Gale Badge"),
        ("MAP_CELESTIA_HIGHLANDS_GYM", "Solene's Gym", "MAP_CELESTIA_HIGHLANDS", "Solene", "Astral Badge"),
        ("MAP_HARBOR_CITY_GYM", "Kael's Gym", "MAP_HARBOR_CITY", "Kael", "Anchor Badge"),
        ("MAP_ICEVEIL_TOWN_GYM", "Frost's Gym", "MAP_ICEVEIL_TOWN", "Frost", "Glacier Badge"),
        ("MAP_STORMPEAK_CITY_GYM", "Vesper's Gym", "MAP_STORMPEAK_CITY", "Vesper", "Tempest Badge"),
        ("MAP_TWILIGHT_TOWN_GYM", "Liora's Gym", "MAP_TWILIGHT_TOWN", "Liora", "Dusk Badge"),
        ("MAP_AURORA_CITY_GYM", "Helios's Gym", "MAP_AURORA_CITY", "Helios", "Dawn Badge"),
    ]:
        indoor[iid] = {"name": name, "kind": "gym", "parent": parent, "w": 24, "h": 18,
                       "mode": "expand_new", "layout": iid.replace("MAP_", "LAYOUT_"),
                       "leader": leader, "badge": badge}
    out = {
        "version": "4.2-pret-registration",
        "policy": "asterra_unique",
        "starting_map": "MAP_ASTER_HAVEN",
        "starting_spawn": {"x": 8, "y": 16},
        "counts": {"outdoor": len(outdoor), "indoor": len(indoor), "total": len(outdoor)+len(indoor)},
        "early_path_priority": [
            "MAP_ASTER_HAVEN", "MAP_ASTER_HAVEN_PLAYER_HOME", "MAP_ASTER_HAVEN_NOVA_HOME",
            "MAP_ASTER_HAVEN_LYRA_LAB", "MAP_ASTER_HAVEN_POKECENTER", "MAP_ASTER_HAVEN_MART",
            "MAP_ROUTE1", "MAP_ECLIPSE_HAVEN", "MAP_ECLIPSE_HAVEN_POKECENTER",
            "MAP_ECLIPSE_HAVEN_MART", "MAP_ECLIPSE_HAVEN_GYM",
        ],
        "outdoor": outdoor, "indoor": indoor,
    }
    Path("data/maps/pret_map_registration.json").write_text(json.dumps(out, indent=2) + "\n")
    print(f"Wrote pret_map_registration.json ({out['counts']['total']} maps)")

if __name__ == "__main__":
    main()
