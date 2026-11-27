# Fans out the MCU (U1) and swaps 15 pairs of signals, so each one leaves toward its own half of the keyboard.
# Needed because U1 moved from the back to the front, which mirrored its pins.
# The via places are the mock's (slack_mock.kicad_pcb), mirrored left to right. The encoder vias
# beside U1 are lined up with their pads (up to 0.12 mm), so every gap is at least 0.2 mm.
# Close KiCad's board and schematic first. Commit first: git is the undo.
import re
import uuid
from pathlib import Path

HERE = Path(__file__).parents[2] / "v1-electronics"
BOARD = HERE / "slack.kicad_pcb"
SHEET = HERE / "controller.kicad_sch"

# U1 pads that trade signals
SWAP = [(3, 49), (4, 48), (5, 47), (6, 46), (7, 45), (8, 44), (9, 43), (10, 42), (11, 41),
        (13, 39), (16, 38), (19, 36), (20, 26), (22, 25), (23, 24)]

# U1 pad: its via or vias, in mm from the centre of U1
VIAS = {
    3: [(-5.40, -1.85)], 4: [(-5.40, -0.25)], 5: [(-3.00, 0.15)], 6: [(-5.40, 0.55)], 7: [(-3.00, 0.95)],
    8: [(-5.40, 1.35)], 9: [(-3.00, 1.75)], 10: [(-5.40, 2.15)], 11: [(-3.00, 2.55)], 13: [(-3.00, 3.35)],
    16: [(-4.00, 7.90)], 19: [(-2.01, 5.50)], 20: [(-1.74, 8.06)], 22: [(-0.94, 8.04)], 23: [(-0.41, 5.54)],
    24: [(-0.14, 8.09)], 25: [(0.39, 5.57)], 26: [(0.66, 8.04)], 36: [(3.75, 5.67)], 38: [(3.00, 4.15)],
    39: [(5.40, 3.75)], 41: [(5.40, 2.95)], 42: [(3.00, 2.55)], 43: [(3.00, 1.75)], 44: [(6.20, 1.35)],
    45: [(3.00, 0.95)], 46: [(5.40, 0.55)], 47: [(3.00, 0.15)], 48: [(5.40, -0.25)], 49: [(3.00, -0.65)],
    56: [(-2.00, 1.30), (-2.00, -0.20)], 57: [(-1.20, 1.30), (-1.20, -0.20)], 58: [(-0.40, 1.30), (-0.40, -0.20)],
    59: [(0.40, 1.30), (0.40, -0.20)], 60: [(1.20, 1.30), (1.20, -0.20)], 61: [(2.00, 1.30), (2.00, -0.20)],
}

board = BOARD.read_text()
start = board.rindex("\n\t(footprint ", 0, board.index('"Reference" "U1"'))
end = board.index("\n\t)\n", start)
u1 = board[start:end]
cx, cy = map(float, re.search(r"\n\t\t\(at (\S+) ([^\s)]+)", u1).groups())

# pad number -> (x, y, net), before the swap
pads = {int(n): (float(x), float(y), net) for n, x, y, net in
        re.findall(r'\(pad "(\d+)".*?\(at (\S+) ([^\s)]+).*?\(net "([^"]*)"\)', u1, re.S)}
assert pads[3][2] == "/MCU/Column8", "the swap is already done"
other = {pads[a][2]: pads[b][2] for pair in SWAP for a, b in (pair, pair[::-1])}

# 1. board: swap the nets on U1's pads
u1 = re.sub(r'\(net "([^"]*)"\)', lambda m: f'(net "{other.get(m[1], m[1])}")', u1)

# 2. board: one short trace and one 0.6/0.3 mm via per entry in VIAS
copper = ""
for pad, places in VIAS.items():
    x, y, net = pads[pad]
    net = other.get(net, net)
    width = 0.127 if re.match(r"/MCU/(Row|Column)", net) else 0.2
    for vx, vy in places:
        copper += f'''
\t(segment
\t\t(start {cx + x:.6f} {cy + y:.6f})
\t\t(end {cx + vx:.6f} {cy + vy:.6f})
\t\t(width {width})
\t\t(layer "F.Cu")
\t\t(net "{net}")
\t\t(uuid "{uuid.uuid4()}")
\t)
\t(via
\t\t(at {cx + vx:.6f} {cy + vy:.6f})
\t\t(size 0.6)
\t\t(drill 0.3)
\t\t(layers "F.Cu" "B.Cu")
\t\t(net "{net}")
\t\t(uuid "{uuid.uuid4()}")
\t)'''
board = board[:start] + u1 + board[end:end + 3] + copper + board[end + 3:]

# 3. board: the four vias already at U1 go from 0.5/0.2 to 0.6/0.3; SDA and RESET also move up to 0.02 mm for the 0.2 mm gap
for old, new in {
    "191.845467 29.430725": "191.835467 29.430725",  # SDA
    "192.635467 29.430725": "192.635467 29.430725",  # SCL
    "193.705467 27.060725": "193.705467 27.080725",  # RESET
    "196.083867 28.298425": "196.083867 28.298425",  # charger interrupt
}.items():
    small = f"(at {old})\n\t\t(size 0.5)\n\t\t(drill 0.2)"
    assert small in board, old
    board = board.replace(small, f"(at {old})\n\t\t(size 0.6)\n\t\t(drill 0.3)")
    board = board.replace(f" {old})", f" {new})")  # the via and the trace ends on it

# 4. schematic: swap the same names on the labels that touch U1 (its pins are at x 177.8 and 218.44)
def sheet_name(net):
    return net.split("/")[-1].replace("Chip1", "LEDMatrix1").replace("Chip2", "LEDMatrix2")

names = {sheet_name(a): sheet_name(b) for a, b in other.items()}
sheet, count = re.subn(
    r'(label ")([^"]*)("(?:\n\t\t\(shape \w+\))?\n\t\t\(at (?:177\.8|218\.44) )',
    lambda m: m[1] + names.get(m[2], m[2]) + m[3], SHEET.read_text())

BOARD.write_text(board)
SHEET.write_text(sheet)
print(f"swapped {len(SWAP)} pairs, added {sum(map(len, VIAS.values()))} vias")
