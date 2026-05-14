#!/usr/bin/env python3
"""Spanish drill entry point — pick a drill and run it."""

import engine
from drills.conjugation import ConjugationDrill
from drills.si import SiDrill
from drills.grammar import SerEstarDrill, PorParaDrill
from drills.pres_subj import PresSubjDrill

DRILLS = [
    ConjugationDrill,
    PresSubjDrill,
    SiDrill,
    SerEstarDrill,
    PorParaDrill,
]


def main():
    print(f"\n{engine.BO}{engine.clr('  Spanish Driller', engine.C)}{engine.RE}")
    print(f"  {engine.BO}Choose a drill:{engine.RE}")
    for i, cls in enumerate(DRILLS, 1):
        print(f"    {engine.clr(str(i), engine.Y)})  {cls.name}")
    print()

    while True:
        try:
            raw = input("  > ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if raw.isdigit() and 1 <= int(raw) <= len(DRILLS):
            break
        print(engine.clr(f"  Enter a number 1–{len(DRILLS)}.", engine.R))

    drill = DRILLS[int(raw) - 1]()

    if not drill.setup():
        return

    drill.show_cheatsheet()

    data = engine.load_data(drill.data_file)
    engine.run_quiz(drill, data)


if __name__ == "__main__":
    main()
