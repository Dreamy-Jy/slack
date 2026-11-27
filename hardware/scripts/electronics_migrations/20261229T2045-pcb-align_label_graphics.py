"""Align the silkscreen graphics of the debug port (J3) and the two lights (D90, D87).

What it does (silkscreen only; no part, pad or track moves):
1. Debug port: each letter and its bar become one tab, 0.90 mm wide, centred on its pin.
   The letter D moves 0.019 mm left, because its box was not centred on the pin.
2. Lights: the frame becomes an exact 8 x 8 mm square, divider in the middle.
   All corner legs are 1.6 mm, all gaps in the sides are 1.0 mm, all lines are 0.2 mm wide.
3. Lights: the CHRG and PLUG tags get the same size and the same centre.

Save the board and close KiCad first. Commit first: git is the undo.
Run from the repo: python3 hardware/scripts/electronics_migrations/20261229T2045-pcb-align_label_graphics.py
"""
import pathlib
import re

BOARD = pathlib.Path(__file__).resolve().parents[2] / "v1-electronics" / "slack.kicad_pcb"
L, R, T, M, B = 215.9, 223.9, 17.2, 21.2, 25.2  # light frame: left, right, top, middle, bottom

LINES = {  # uuid start: (start, end)
    "90b0f135": ((L, T), (L, 18.8)), "fed360b8": ((R, T), (R, 18.8)),
    "101290b4": ((L, 19.8), (L, 22.6)), "2a6088de": ((R, 19.8), (R, 22.6)),
    "f346addf": ((L, 23.6), (L, B)), "1705c824": ((R, 23.6), (R, B)),
    "6953d852": ((L, T), (L + 1.6, T)), "5c23371b": ((R - 1.6, T), (R, T)),
    "8310c678": ((L, M), (R, M)), "7a419a36": ((L, B), (R, B)),
}
TEXTS = {"6b64358f": (201.881, 31.29), "8875c268": (222.2, 20.64), "021413c5": (222.181, 24.64)}  # D, CHRG, PLUG
TABS = {"c870c87c": 201.9, "ab9b0be0": 202.9, "27f10f68": 203.9}  # bar: x of its pin
FILL = {  # square off the edges of the two tags (new items in the light group)
    "5b0f6c1e-7a52-4c0e-9d53-2f1c8e4a9b01": ((220.5, 20.033), (220.59, 21.15)),
    "5b0f6c1e-7a52-4c0e-9d53-2f1c8e4a9b02": ((220.5, 24.033), (220.69, 25.15)),
    "5b0f6c1e-7a52-4c0e-9d53-2f1c8e4a9b03": ((223.71, 24.033), (223.85, 25.15)),
}
n = lambda v: f"{v:.4f}".rstrip("0").rstrip(".")

s = BOARD.read_text()
assert next(iter(FILL)) not in s, "this script already ran on this board"


def edit(uid, change):  # apply change() to the one item with this uuid
    global s
    i = s.index(f'(uuid "{uid}')
    a, b = s.rindex("\n\t(gr_", 0, i) + 1, s.index("\n\t)\n", i) + 4
    s = s[:a] + change(s[a:b]) + s[b:]


for uid, (p, q) in LINES.items():
    def line(t):
        t = re.sub(r"\(start [^)]*\)", f"(start {n(p[0])} {n(p[1])})", t)
        t = re.sub(r"\(end [^)]*\)", f"(end {n(q[0])} {n(q[1])})", t)
        return re.sub(r"\(width [^)]*\)", "(width 0.2)", t)
    edit(uid, line)

for uid, (x, y) in TEXTS.items():
    edit(uid, lambda t: re.sub(r"\(at [^)]*\)", f"(at {n(x)} {n(y)} 0)", t, count=1))

for uid, x in TABS.items():  # rectangle -> U shape: a bar with two thin sides up to the top of the letter box
    pts = [(-.45, 30.65), (-.41, 30.65), (-.41, 31.82), (.41, 31.82), (.41, 30.65), (.45, 30.65), (.45, 32.44), (-.45, 32.44)]
    xy = " ".join(f"(xy {n(x + dx)} {n(y)})" for dx, y in pts)
    edit(uid, lambda t: re.sub(r"\(gr_rect\n\t\t\(start [^)]*\)\n\t\t\(end [^)]*\)", f"(gr_poly\n\t\t(pts\n\t\t\t{xy}\n\t\t)", t))

new = "".join(
    f'\t(gr_rect\n\t\t(start {n(p[0])} {n(p[1])})\n\t\t(end {n(q[0])} {n(q[1])})\n\t\t(stroke\n\t\t\t(width 0)\n\t\t\t(type default)\n\t\t)\n'
    f'\t\t(fill yes)\n\t\t(layer "F.SilkS")\n\t\t(uuid "{u}")\n\t)\n' for u, (p, q) in FILL.items())
i = s.index("(members ", s.index('(uuid "75645eb7')) + len("(members ")
s = s[:i] + " ".join(f'"{u}"' for u in FILL) + " " + s[i:]
s = s.rstrip()
BOARD.write_text(s[:-1] + new + ")\n")
print({"lines": len(LINES), "texts": len(TEXTS), "tabs": len(TABS), "new": len(FILL)})
