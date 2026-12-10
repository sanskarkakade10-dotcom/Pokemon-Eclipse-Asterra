#!/usr/bin/env python3
"""
Apply level curve balancing to encounter and trainer data.
Reads data/balancing/level_curve.json and scales levels across routes/gyms.
"""
import json
from pathlib import Path

def apply_balancing(curve_path="data/balancing/level_curve.json", encounters_dir="data/encounters", trainers_dir="data/trainers", output_suffix="_balanced"):
    with open(curve_path) as f:
        curve = json.load(f)

    # Simple scaling example: apply route multipliers
    for enc_file in Path(encounters_dir).glob("*.json"):
        with open(enc_file) as f:
            data = json.load(f)
        route = enc_file.stem
        mult = curve.get("routes", {}).get(route, {}).get("level_multiplier", 1.0)
        if "encounters" in data:
            for enc in data["encounters"]:
                if "level" in enc:
                    enc["level"] = int(enc["level"] * mult)
                if "min_level" in enc:
                    enc["min_level"] = int(enc["min_level"] * mult)
                if "max_level" in enc:
                    enc["max_level"] = int(enc["max_level"] * mult)
        out_path = enc_file.with_name(enc_file.stem + output_suffix + enc_file.suffix)
        with open(out_path, "w") as out:
            json.dump(data, out, indent=2)
        print(f"Balanced encounters: {enc_file.name} -> {out_path.name}")

    for tr_file in Path(trainers_dir).glob("*.json"):
        with open(tr_file) as f:
            data = json.load(f)
        # Similar scaling for party levels
        if isinstance(data, list):
            for trainer in data:
                if "party" in trainer:
                    for mon in trainer["party"]:
                        if "level" in mon:
                            mon["level"] = int(mon["level"] * 1.1)  # example gym/trainer boost
        out_path = tr_file.with_name(tr_file.stem + output_suffix + tr_file.suffix)
        with open(out_path, "w") as out:
            json.dump(data, out, indent=2)
        print(f"Balanced trainers: {tr_file.name} -> {out_path.name}")

    print("Balancing application complete. Review _balanced files before injection.")

if __name__ == "__main__":
    apply_balancing()
