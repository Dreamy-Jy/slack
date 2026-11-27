"""Board part of 20261229T2200-sch-fix_USB_data_wires.py: swap the two USB data nets at the plug (J1).

J1 pads A6, B6 -> USB.D+. J1 pads A7, B7 -> USB.D-.
The tracks and vias that touch J1 get the net of their pad. No copper moves.

Save the board and close KiCad first. Commit first: git is the undo.
"""
import pathlib
import re

BOARD = pathlib.Path(__file__).resolve().parents[2] / "v1-electronics" / "slack.kicad_pcb"
P, N = '(net "/MCU/USB.D+")', '(net "/MCU/USB.D-")'
COPPER = "456219f0 8bbad2c2 233d2c46 4fd06f35 6d465a18 785f529d b7cc8fcb cb092843 ec903a2d".split()
s = BOARD.read_text()


def flip(a, b):
    global s
    t = s[a:b]
    assert t.count(P) + t.count(N) == 1, t
    s = s[:a] + (t.replace(P, N) if P in t else t.replace(N, P)) + s[b:]


start = s.rindex("\n\t(footprint ", 0, s.index('(property "Reference" "J1"'))
for pad in "A6", "B6", "A7", "B7":
    a = s.index(f'\n\t\t(pad "{pad}"', start)
    flip(a, s.index("\n\t\t)", a))
for uuid in COPPER:
    m = list(re.finditer(r'\n\t\((?:segment|via)\n(?:\t\t.*\n)*?\t\t\(uuid "%s[^\n]*\n' % uuid, s))
    assert len(m) == 1, uuid
    flip(*m[0].span())
BOARD.write_text(s)
print("4 pads and 9 copper pieces changed")
