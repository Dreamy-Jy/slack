"""Move FL1 up 0.0193 mm, so that its centre is on the centre of the USB pins of U1 (pins 34, 35).

What it does (text edits only):
1. FL1: y 29.5 -> 29.4807.
2. The two USB tracks from U1 to FL1 become straight: the small jog near FL1 (4 pieces) goes away.

Save the board and close KiCad first. Commit first: git is the undo.
Run from the repo: python3 hardware/scripts/electronics_migrations/20261229T2110-pcb-align_FL1_to_mcu.py
"""
import pathlib
import re

BOARD = pathlib.Path(__file__).resolve().parents[2] / "v1-electronics" / "slack.kicad_pcb"
MOVE = {  # track: (start, end)
    "47796eb6": ("195.9295 29.2747", "204.056 29.2747"), "5fea0983": ("204.056 29.2747", "204.1 29.2307"),  # D+
    "dba1c5f1": ("195.9295 29.6867", "204.056 29.6867"), "d0f8c3fe": ("204.056 29.6867", "204.1 29.7307"),  # D-
}
DELETE = ["eb73b425", "8aa7f98e", "220f1ce1", "785f4bc5"]

s = BOARD.read_text()
i = s.index('(property "Reference" "FL1"')
a = s.rindex("\n\t(footprint ", 0, i)
assert s[a:i].count("(at 204.4 29.5 -90)") == 1, "FL1 is not where this script expects it"
s = s[:a] + s[a:i].replace("(at 204.4 29.5 -90)", "(at 204.4 29.4807 -90)") + s[i:]

for uid in [*MOVE, *DELETE]:
    i = s.index(f'\n\t\t(uuid "{uid}')
    a, b = s.rindex("\n\t(segment\n", 0, i) + 1, s.index("\n\t)\n", i) + 4
    t = ""
    if uid in MOVE:
        t = re.sub(r"\(start [^)]*\)", f"(start {MOVE[uid][0]})", s[a:b])
        t = re.sub(r"\(end [^)]*\)", f"(end {MOVE[uid][1]})", t)
    s = s[:a] + t + s[b:]
for uid in DELETE:  # also remove them from their group
    s, k = re.subn(rf'\s*"{uid}[0-9a-f-]*"', "", s)
    assert k == 1, uid
BOARD.write_text(s)
print({"moved": "FL1", "tracks changed": len(MOVE), "pieces deleted": len(DELETE)})
