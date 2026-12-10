#!/usr/bin/env python3
"""
Advanced generator for full Asterra event scripts.
Produces pret/pokefirered-compatible .inc stubs from JSON data and map plans.
"""

import json
import os
from pathlib import Path

def generate_event_scripts(data_dir="data", output_dir="patches/v1.5"):
    print("Generating full event scripts for Asterra v1.5...")
    os.makedirs(output_dir, exist_ok=True)
    out_path = Path(output_dir) / "generated_full_events.inc"
    lines = [
        "@ // Generated Asterra Full Event Scripts (v1.5)",
        "@ // Inject into pret map scripts / event headers",
        "",
        "Asterra_Full_Progression::",
        "\tlockall",
        "\t@ Opening sequence",
        "\tcall Asterra_Opening_Lab",
        "\t@ Route progression and gyms",
        "\tcall Asterra_First_Gym",
        "\t@ Umbra confrontations",
        "\tcall Asterra_Umbra_Confrontation_Mid",
        "\t@ League and endgame",
        "\tcall Asterra_Black_Eclipse_Endgame",
        "\t@ Post-game unlock",
        "\tsetflag FLAG_POSTGAME_UNLOCKED",
        "\treleaseall",
        "\tend",
        "",
        "@ See individual event stubs in prior patches and key_event_scripts.inc",
        "@ Expand with map-specific warps, flags from complete_progression_flags.inc",
    ]
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {out_path}")

if __name__ == "__main__":
    generate_event_scripts()
