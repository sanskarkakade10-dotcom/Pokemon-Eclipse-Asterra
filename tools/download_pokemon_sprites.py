#!/usr/bin/env python3
"""Download Asterra Pokémon sprites from the two approved sources.

1. pokesprite (msikma) — menu icons and gen8 battle sprites
   https://msikma.github.io/pokesprite/overview/dex-gen7.html
2. PokéAPI sprites bulk
   https://pokeapi.github.io/sprites/bulk.html

Does not vendor the FireRed ROM. Re-run is safe (skips existing files).
"""

import argparse
import urllib.request
from pathlib import Path

POKEAPI = "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/{dex}.png"
POKESPRITE_ICON = "https://raw.githubusercontent.com/msikma/pokesprite/master/icons/pokemon/regular/{name}.png"
POKESPRITE_GEN8 = "https://raw.githubusercontent.com/msikma/pokesprite/master/pokemon-gen8/regular/{name}.png"

# National dex ids. Starters Gen I–IX plus the early Asterra land table.
SPECIES = {
    "bulbasaur": 1, "charmander": 4, "squirtle": 7,
    "chikorita": 152, "cyndaquil": 155, "totodile": 158,
    "treecko": 252, "torchic": 255, "mudkip": 258,
    "turtwig": 387, "chimchar": 390, "piplup": 393,
    "snivy": 495, "tepig": 498, "oshawott": 501,
    "chespin": 650, "fennekin": 653, "froakie": 656,
    "rowlet": 722, "litten": 725, "popplio": 728,
    "grookey": 810, "scorbunny": 813, "sobble": 816,
    "sprigatito": 906, "fuecoco": 909, "quaxly": 912,
    "pidgey": 16, "rattata": 19, "spearow": 21,
    "oddish": 43, "paras": 46, "bellsprout": 69,
    "nidoran-f": 29, "nidoran-m": 32,
    "caterpie": 10, "metapod": 11, "weedle": 13, "kakuna": 14,
}

GEN8 = {"grookey", "scorbunny", "sobble"}


def fetch(url: str, dest: Path) -> str:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 0:
        return "skip"
    try:
        urllib.request.urlretrieve(url, dest)
    except Exception as exc:  # network or 404
        if dest.exists():
            dest.unlink()
        return f"miss ({exc.__class__.__name__})"
    if dest.stat().st_size < 32:
        dest.unlink()
        return "miss (empty)"
    return "ok"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="graphics/pokemon")
    args = parser.parse_args()
    out = Path(args.out)
    ok = miss = skip = 0
    for name, dex in SPECIES.items():
        results = [
            fetch(POKEAPI.format(dex=dex), out / "pokeapi" / f"{name}.png"),
            fetch(POKESPRITE_ICON.format(name=name), out / "pokesprite" / "icon" / f"{name}.png"),
        ]
        if name in GEN8:
            results.append(fetch(POKESPRITE_GEN8.format(name=name), out / "pokesprite" / "gen8" / f"{name}.png"))
        for result in results:
            if result == "ok":
                ok += 1
            elif result == "skip":
                skip += 1
            else:
                miss += 1
                print(f"  {name}: {result}")
    print(f"sprites: {ok} downloaded, {skip} already present, {miss} unavailable")
    if ok + skip == 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
