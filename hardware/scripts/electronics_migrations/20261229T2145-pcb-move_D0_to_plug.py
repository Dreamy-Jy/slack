"""Move D0 (USB surge protection) directly to the USB plug, position B.

What it does (text edits only):
1. D0: (210.2, 27.81) -> (210.7, 26.55), same rotation.
2. The tag "USB-C" becomes "USB" and moves to the left corner of the plug frame, to make room for D0.
No track moves: D0 has no tracks yet.

Save the board and close KiCad first. Commit first: git is the undo.
Run from the repo: python3 hardware/scripts/electronics_migrations/20261229T2145-pcb-move_D0_to_plug.py
"""
import pathlib

BOARD = pathlib.Path(__file__).resolve().parents[2] / "v1-electronics" / "slack.kicad_pcb"
s = BOARD.read_text()


def swap(a, b, old, new):  # replace old with new, one time, inside s[a:b]
    global s
    assert s[a:b].count(old) == 1, old
    s = s[:a] + s[a:b].replace(old, new) + s[b:]


i = s.index('(property "Reference" "D0"')
swap(s.rindex("\n\t(footprint ", 0, i), i, "(at 210.2 27.81 -90)", "(at 210.7 26.55 -90)")
i = s.index('(gr_text "USB-C"')
swap(i, i + 60, '"USB-C"', '"USB"')
swap(i, i + 60, "(at 210.325 24.78 0)", "(at 206.009 24.78 0)")
BOARD.write_text(s)
print("D0 moved, tag moved")
