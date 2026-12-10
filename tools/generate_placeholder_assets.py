#!/usr/bin/env python3
"""
Generate placeholder asset lists and notes for Asterra graphics pipeline.
Produces JSON of required sprites, tilesets, and UI elements for pret conversion.
"""
import json
from pathlib import Path

def generate_assets(output_path="data/graphics/required_assets.json"):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    assets = {
        "overworld_sprites": [
            "player_male", "player_female", "rival_nova", "professor_lyra",
            "umbra_grunt", "umbra_admin", "eclipse_sovereign", "gym_leaders"
        ],
        "pokemon_sprites": "All Gen I-III + residual legendaries (Celebi, Rayquaza, Darkrai, Giratina)",
        "tilesets": [
            "aster_haven_town", "route_general", "verdant_forest", "eclipse_ruins",
            "nocturne_hollow", "eclipse_depths", "pokemon_league", "black_eclipse_zone"
        ],
        "ui_elements": ["eclipse_badge", "asterra_title_screen", "eclipse_cycle_icons"],
        "notes": "Convert via gbagfx after creating in Aseprite/Photoshop. Place in pret graphics/ after overlay."
    }
    with open(output_path, "w") as f:
        json.dump(assets, f, indent=2)
    print(f"Required assets list generated at {output_path}")

if __name__ == "__main__":
    generate_assets()
