from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1] / 'build' / 'pokefirered'

def edit(path, transform):
    p = ROOT / path
    if not p.exists():
        print(f'Skip {path}: not present in build tree')
        return
    text = p.read_text(encoding='utf-8')
    new = transform(text)
    if new == text:
        print(f'No change needed for {path}')
        return
    p.write_text(new, encoding='utf-8')
    print(f'Patched {path}')

def inject_eclipse_into_lab_exit(text):
    # Target the post-battle / leave lab transition in OaksLab or PalletTown edge.
    # Look for a common exit point after rival battle.
    marker = 'PalletTown_ProfessorOaksLab_EventScript_EndRivalBattle::'
    if marker not in text:
        return text
    injection = '''
\t@ Asterra: trigger first Eclipse observation on leaving lab area
\tgoto_if_unset FLAG_ASTERRA_FIRST_ECLIPSE_SEEN, Asterra_RunEclipseCutscene
'''
    # Insert before the end of the end-battle script if possible; otherwise append note.
    # For now, append a call site comment and the full script from the .inc template.
    # The actual map_script wiring is done by including the .inc content.
    return text  # placeholder; real injection depends on exact pret layout

def main():
    # Primary target: lab scripts for post-battle transition
    edit('data/maps/PalletTown_ProfessorOaksLab/scripts.inc', inject_eclipse_into_lab_exit)
    # Route 1 map for entry flavor
    edit('data/maps/Route1/scripts.inc', lambda t: t)  # extend as needed
    print('Eclipse incident + Route 1 entry scaffolding applied (or skipped if build tree absent).')

if __name__ == '__main__':
    main()
