"""MCU (U1): fan out the last used pins. Signals: CC2, CC1, SWDIO, SWDCLK. Power: V_REG0, +5V, V_BUS, at their capacitors.
Close the board in KiCad first. Run once. Git is the undo."""
import re, sys, uuid
from pathlib import Path

V1 = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "v1-electronics"
pcb = V1 / "slack.kicad_pcb"
CX, CY = 190.635467, 23.730725                        # centre of U1; all places below are from here, in mm

# net, trace width, start (pad), end, via at the end?
COPPER = [
    ("/MCU/USB.CC2", 0.2, (-4.65, 2.95), (-5.40, 2.95), True),    # pin 12
    ("/MCU/USB.CC1", 0.2, (-4.65, 3.75), (-5.40, 3.75), True),    # pin 14
    ("/MCU/SWDIO",   0.2, (4.65, -1.85), (5.40, -1.85), True),    # pin 51
    ("/MCU/SWDCLK",  0.2, (4.65, -2.65), (5.40, -2.65), True),    # pin 53
    ("+5V",          0.6, (2.70, 9.10),  (3.75, 9.10),  True),    # pin 30, at C51
    ("+5V",          0.6, (2.70, 9.60),  (3.75, 10.00), True),
    ("V_BUS",        0.6, (6.01, 9.05),  (7.00, 9.05),  True),    # pin 32, at C53
    ("V_REG0",       0.3, (0.55, 9.21),  (-0.50, 9.21), True),    # pin 28, at C52
    ("V_REG0",       0.3, (-0.50, 9.21), (-2.35, 9.21), False),   # on to the I2C pull-ups R59 and R58
]

board = pcb.read_text()
assert f"(at {CX} {CY})" in board, "U1 moved"
new = ""
for net, width, a, b, has_via in COPPER:
    (x1, y1), (x2, y2) = [(f"{CX + x:.6f}", f"{CY + y:.6f}") for x, y in (a, b)]
    new += f'\n\t(segment\n\t\t(start {x1} {y1})\n\t\t(end {x2} {y2})\n\t\t(width {width})\n\t\t(layer "F.Cu")\n\t\t(net "{net}")\n\t\t(uuid "{uuid.uuid4()}")\n\t)'
    if has_via:
        new += f'\n\t(via\n\t\t(at {x2} {y2})\n\t\t(size 0.6)\n\t\t(drill 0.3)\n\t\t(layers "F.Cu" "B.Cu")\n\t\t(net "{net}")\n\t\t(uuid "{uuid.uuid4()}")\n\t)'
at = board.index("\n\t(segment\n")
pcb.write_text(board[:at] + new + board[at:])
