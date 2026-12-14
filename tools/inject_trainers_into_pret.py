#!/usr/bin/env python3
"""
Inject Asterra Gym Leader and Rival (Nova) parties into a pret/pokefirered tree.

Modifies trainer party source files in-place so the built ROM uses Asterra levels
and Gen-1-legal teams from data/trainers/gym_leaders.json design.

Maps Kanto gym slots -> Asterra leaders:
  Brock -> Aurelia (Water) — first gym, levels ~12-15
  Misty -> Maren (Flying) — ~17-20
  Lt.Surge -> Solene (Psychic) — ~21-25
  Erika -> Kael (Steel) — ~26-30
  Koga -> Frost (Ice) — ~30-34
  Sabrina -> Vesper (Electric) — ~34-38
  Blaine -> Liora (Dark) — ~38-42
  Giovanni -> Helios (Fire) — ~42-48

Rival parties upgraded toward progressive Nova difficulty (Gen 1 only).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

# Party blocks as pret-style C initializer lines (species, level only — moves left to defaults)
# Format matches common pret trainer_parties.h style loosely; injector also does level bulk bumps.

GYM_PARTY_SPECIES = {
    # order: first gym -> eighth
    "brock": [
        ("SPECIES_SQUIRTLE", 12),
        ("SPECIES_STARYU", 13),
        ("SPECIES_PSYDUCK", 14),
        ("SPECIES_WARTORTLE", 15),
    ],
    "misty": [
        ("SPECIES_PIDGEY", 17),
        ("SPECIES_SPEAROW", 18),
        ("SPECIES_PIDGEOTTO", 19),
        ("SPECIES_FEAROW", 20),
    ],
    "surge": [
        ("SPECIES_ABRA", 22),
        ("SPECIES_KADABRA", 23),
        ("SPECIES_SLOWPOKE", 24),
        ("SPECIES_MR_MIME", 25),
    ],
    "erika": [
        ("SPECIES_MAGNEMITE", 27),
        ("SPECIES_MAGNETON", 28),
        ("SPECIES_ONIX", 29),
        ("SPECIES_SCYTHER", 30),
    ],
    "koga": [
        ("SPECIES_SEEL", 31),
        ("SPECIES_DEWGONG", 32),
        ("SPECIES_CLOYSTER", 33),
        ("SPECIES_JYNX", 34),
    ],
    "sabrina": [
        ("SPECIES_PIKACHU", 35),
        ("SPECIES_ELECTRODE", 36),
        ("SPECIES_MAGNETON", 37),
        ("SPECIES_JOLTEON", 38),
    ],
    "blaine": [
        ("SPECIES_GOLBAT", 39),
        ("SPECIES_HYPNO", 40),
        ("SPECIES_UMBREON", 41),
        ("SPECIES_GOLBAT", 42),
    ],
    "giovanni": [
        ("SPECIES_ARCANINE", 44),
        ("SPECIES_NINETALES", 45),
        ("SPECIES_RAPIDASH", 46),
        ("SPECIES_CHARIZARD", 48),
    ],
}

# Name tokens that often appear in party array identifiers
GYM_NAME_ALIASES = {
    "brock": ["Brock", "BROCK", "brock"],
    "misty": ["Misty", "MISTY", "misty"],
    "surge": ["Surge", "LtSurge", "LTSURGE", "lt_surge", "Lt_Surge"],
    "erika": ["Erika", "ERIKA", "erika"],
    "koga": ["Koga", "KOGA", "koga"],
    "sabrina": ["Sabrina", "SABRINA", "sabrina"],
    "blaine": ["Blaine", "BLAINE", "blaine"],
    "giovanni": ["Giovanni", "GIOVANNI", "giovanni"],
}


def find_party_files(build_dir: Path) -> list[Path]:
    candidates = []
    for pattern in (
        "**/trainer_parties.h",
        "**/trainer_parties.c",
        "**/trainer_parties.inc",
        "**/parties.h",
        "**/trainers.h",
    ):
        candidates.extend(build_dir.glob(pattern))
    # de-dupe
    seen = set()
    out = []
    for p in candidates:
        rp = p.resolve()
        if rp not in seen and p.is_file():
            seen.add(rp)
            out.append(p)
    return out


def bump_levels_in_text(text: str, min_level: int, max_level: int, target_base: int) -> tuple[str, int]:
    """Raise .level = N or level, N patterns toward target band."""
    changed = 0

    def repl_level(m):
        nonlocal changed
        n = int(m.group(1))
        if n < min_level:
            return m.group(0)
        # scale toward target_base while preserving relative order
        new = max(n, target_base - 2)
        if new != n:
            changed += 1
            return m.group(0).replace(str(n), str(new), 1)
        return m.group(0)

    text2 = re.sub(r"\.level\s*=\s*(\d+)", repl_level, text)
    text2 = re.sub(r"\blevel\s*,\s*(\d+)", repl_level, text2)
    return text2, changed


def inject_species_levels(text: str, leader_key: str) -> tuple[str, int]:
    """Best-effort: within blocks that mention the gym name, rewrite SPECIES_ and levels."""
    party = GYM_PARTY_SPECIES[leader_key]
    aliases = GYM_NAME_ALIASES[leader_key]
    changed = 0

    # If the file has a static array named after the leader, replace SPECIES_ lines in that region
    for alias in aliases:
        # Find array-like regions
        pattern = re.compile(
            rf"(s?{alias}[A-Za-z0-9_]*Mons?\[\][^=]*=\s*\{{)(.*?)(\n\s*\}};)",
            re.IGNORECASE | re.DOTALL,
        )

        def repl_block(m):
            nonlocal changed
            body = m.group(2)
            # Replace up to len(party) SPECIES_ tokens in order
            species_iter = iter(party)
            def repl_spec(ms):
                nonlocal changed
                try:
                    spec, lvl = next(species_iter)
                    changed += 1
                    # keep surrounding formatting; only swap species token
                    return ms.group(0).replace(ms.group(1), spec)
                except StopIteration:
                    return ms.group(0)

            body2 = re.sub(r"\b(SPECIES_[A-Z0-9_]+)\b", repl_spec, body)
            # Bump levels in block
            levels = [p[1] for p in party]
            li = 0

            def repl_lvl(ml):
                nonlocal li, changed
                if li < len(levels):
                    new = str(levels[li])
                    li += 1
                    if ml.group(1) != new:
                        changed += 1
                    return ml.group(0).replace(ml.group(1), new, 1)
                return ml.group(0)

            body2 = re.sub(r"\.level\s*=\s*(\d+)", repl_lvl, body2)
            return m.group(1) + body2 + m.group(3)

        text, n = pattern.subn(repl_block, text)
        if n:
            break

    return text, changed


def patch_rival_levels(text: str) -> tuple[str, int]:
    """Increase rival party levels for a progressively harder Nova feel."""
    changed = 0
    # Common rival identifiers
    if not re.search(r"[Rr]ival|BLUE|Blue|NOVA|Nova", text):
        return text, 0

    def bump(m):
        nonlocal changed
        n = int(m.group(1))
        if 5 <= n <= 55:
            new = min(n + 3, 62)
            if new != n:
                changed += 1
                return m.group(0).replace(str(n), str(new), 1)
        return m.group(0)

    # Only touch lines that look like rival party context — heuristic: whole file if rival in name
    text2 = re.sub(r"\.level\s*=\s*(\d+)", bump, text)
    return text2, changed


def main():
    if len(sys.argv) < 2:
        print("Usage: inject_trainers_into_pret.py <pokefirered_build_dir>")
        sys.exit(1)

    build_dir = Path(sys.argv[1])
    if not build_dir.is_dir():
        print(f"error: not a directory: {build_dir}")
        sys.exit(1)

    files = find_party_files(build_dir)
    if not files:
        print("note: no trainer_parties files found; skipping party injection")
        sys.exit(0)

    total = 0
    for path in files:
        original = path.read_text(encoding="utf-8", errors="replace")
        text = original
        file_changes = 0

        for key in GYM_PARTY_SPECIES:
            text, c = inject_species_levels(text, key)
            file_changes += c

        # Rival progressive bump if file mentions rival
        if re.search(r"[Rr]ival|sRival|RIVAL", text):
            text, c = patch_rival_levels(text)
            file_changes += c

        if text != original:
            bak = path.with_suffix(path.suffix + ".asterra.bak")
            if not bak.exists():
                bak.write_text(original, encoding="utf-8")
            path.write_text(text, encoding="utf-8")
            print(f"patched {path.relative_to(build_dir)} ({file_changes} edits)")
            total += file_changes
        else:
            print(f"unchanged {path.relative_to(build_dir)}")

    print(f"Trainer injection complete: {total} edits across {len(files)} file(s)")


if __name__ == "__main__":
    main()
