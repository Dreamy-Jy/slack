# LED controllers IC3 and IC4: puts them the right way round and adds their fan-outs to slack.kicad_pcb.
#   IC3: turned 180 degrees with its small parts and moved up 4 mm, so its LED pins face the left half.
#   IC4: its small parts are mirrored left to right, so they sit beside their own pins.
#   Both: 25 signal vias, two +5V capacitor lanes, and 16 ground vias under the chip.
# Everything below is drawn for IC4, in mm from the centre of the chip. IC3 is the same, turned 180 degrees.
# Close the board in KiCad first. Git is the undo. Run it once.
import re
import uuid
from pathlib import Path

BOARD = Path(__file__).parents[2] / "v1-electronics/slack.kicad_pcb"

# chip pin: its via
VIAS = {
    2: (-2.44, 4.10), 3: (-1.83, 4.72), 4: (-1.22, 4.10), 6: (-0.61, 4.72), 7: (0.00, 4.10), 8: (0.61, 4.72),
    9: (1.22, 4.10), 10: (1.83, 4.72), 11: (2.44, 4.10),
    13: (5.25, 3.86), 14: (5.87, 3.25), 15: (5.25, 2.64), 16: (5.87, 2.03), 17: (5.25, 1.42), 18: (5.87, 0.81),
    19: (5.25, 0.20), 21: (5.25, -1.40), 22: (5.87, -2.01), 23: (5.25, -2.62), 24: (5.87, -3.23),
    25: (3.23, -5.87), 26: (2.62, -5.25), 27: (2.01, -5.87), 28: (1.40, -5.25), 30: (-0.20, -5.25),
}
UP = 4  # mm that IC3 moves up, to keep C24 clear of switch H1-SW6

# capacitor lanes: pin 20 leaves to the right, pin 29 leaves upward. Part: (x, y, angle)
LANES = {
    "IC3": {"C23": (5.34, -0.6, 180), "C22": (8.35, -0.6, 0), "C25": (0.6, -5.34, -90), "C24": (0.6, -8.35, 90)},
    "IC4": {"C28": (5.34, -0.6, 180), "C27": (8.35, -0.6, 0), "C30": (0.6, -5.34, -90), "C29": (0.6, -8.35, 90)},
}
OTHERS = {"IC3": ["C34", "C35", "C36", "R41", "R42", "R43"], "IC4": ["C26", "C31", "C32", "C33", "R45", "R46", "R47"]}
# the old +5V shapes between C22 and C23, and between C24 and C25 (their start corners)
OLD_SHAPES = ("149.93699 44.63", "150.96699 43.8", "145.85699 38.3")

board = BOARD.read_text()


def footprint(ref):
    """Start and end of a footprint's text, and its x, y, angle."""
    at = board.index(f'"Reference" "{ref}"')
    start, end = board.rindex("\n\t(footprint ", 0, at), board.index("\n\t)\n", at) + 3
    place = re.search(r"\n\t\t\(at ([^)]*)\)", board[start:end])[1].split()
    return start, end, [float(v) for v in (place + ["0"])[:3]]


def place(ref, x, y, angle):
    """Moves a footprint. KiCad stores the angles of its pads and texts with the footprint's angle added."""
    global board
    start, end, (_, _, old) = footprint(ref)
    turn = lambda m: f"\n\t\t\t(at {m[1]} {m[2]} {(float(m[3] or 0) + angle - old) % 360:g})"
    text = re.sub(r"\n\t\t\t\(at (\S+) ([^\s)]+)(?: ([^)]+))?\)", turn, board[start:end])
    text = re.sub(r"\n\t\t\(at [^)]*\)", f"\n\t\t(at {x:.6f} {y:.6f} {angle % 360:g})", text, count=1)
    board = board[:start] + text + board[end:]


def fan_out(chip, cx, cy, s):
    """The new copper of one chip. s is 1 for IC4 and -1 for IC3 (turned 180 degrees)."""
    global board
    start, end, _ = footprint(chip)
    net = dict(re.findall(r'\(pad "(\d+)" .*?\(net "([^"]*)"\)', board[start:end], re.S))
    local = {n: (float(y), -float(x)) for n, x, y in
             re.findall(r'\(pad "(\d+)" [^\n]*\n\t\t\t\(at (\S+) ([^\s)]+)', board[start:end])}
    copper, ids = [], []

    def add(kind, body, net_name):
        ids.append(str(uuid.uuid4()))
        copper.append(f'\n\t({kind}{body}\n\t\t(net "{net_name}")\n\t\t(uuid "{ids[-1]}")\n\t)')

    def xy(p):
        return f"{cx + s * p[0]:.6f} {cy + s * p[1]:.6f}"

    def trace(points, width, net_name):
        for a, b in zip(points, points[1:]):
            if a != b:
                add("segment", f'\n\t\t(start {xy(a)})\n\t\t(end {xy(b)})\n\t\t(width {width})\n\t\t(layer "F.Cu")', net_name)

    def via(p, net_name):
        add("via", f'\n\t\t(at {xy(p)})\n\t\t(size 0.6)\n\t\t(drill 0.3)\n\t\t(layers "F.Cu" "B.Cu")', net_name)

    # signals: straight out of the pin, 45 degrees to the via's line, then straight to the via
    for pin, (vx, vy) in VIAS.items():
        px, py = local[str(pin)]
        if abs(px) > abs(py):
            bend = [(3.45, py), (3.45 + abs(vy - py), vy)]
        else:
            out = 1 if py > 0 else -1
            bend = [(px, 3.45 * out), (vx, (3.45 + abs(vx - px)) * out)]
        trace([(px, py), *bend, (vx, vy)], 0.127, net[str(pin)])
        via((vx, vy), net[str(pin)])

    # capacitor lanes: pin, +5V via, small capacitor, ground via, large capacitor, +5V via
    for lane in (lambda r: (r, -0.6), lambda r: (0.6, -r)):
        trace([lane(2.95), lane(4.1), lane(4.86)], 0.2, "+5V")
        trace([lane(5.82), lane(6.5), lane(7.4)], 0.3, "DGND")
        trace([lane(9.3), lane(10.25)], 0.3, "+5V")
        via(lane(4.1), "+5V")
        via(lane(6.5), "DGND")
        via(lane(10.25), "+5V")

    # ground: pins to the centre pad, and 16 vias through it
    for pin in (p for p in local if net[p] == "DGND" and p != "49"):
        px, py = local[pin]
        trace([(px, py), (2 * px / 2.95, py) if abs(px) > abs(py) else (px, 2 * py / 2.95)], 0.2, "DGND")
    for i in range(4):
        for j in range(4):
            via((-1.575 + 1.05 * i, -1.575 + 1.05 * j), "DGND")

    # add the copper, and put it in the chip's group so that they move together
    own = re.search(r'\n\t\t\(uuid "([^"]*)"\)', board[start:end])[1]
    board = board[:end] + "".join(copper) + board[end:]
    member = board.rindex(f'"{own}"') + len(own) + 2
    board = board[:member] + "".join(f' "{i}"' for i in ids) + board[member:]
    print(chip, "vias:", sum("(via" in c for c in copper))


# 1. remove the old +5V shapes that the lanes replace
for block in re.findall(r"\n\t\(gr_rect\n.*?\n\t\)", board, re.S):
    if any(f"(start {corner})" in block for corner in OLD_SHAPES):
        board = board.replace(block, "")
        shape = re.search(r'\(uuid ("[^"]*")\)', block)[1]
        board = re.sub(rf"\s*{shape}", "", board)  # its entry in the group

# 2. IC3 and what belongs to it: 180 degrees around the chip, and UP mm up
x3, y3 = footprint("IC3")[2][:2]
turned = lambda x, y: (2 * x3 - x, 2 * y3 - y - UP)
for ref in ["IC3", *OTHERS["IC3"]]:
    x, y, angle = footprint(ref)[2]
    place(ref, *turned(x, y), angle + 180)
x, y, angle = footprint("C21")[2]
place("C21", 2 * x3 - x, y - UP, angle)  # stays above the chip: a switch is below
for corner, opposite in (("138.27699 42.37", "140.06699 43.82"), ("138.27699 43.2", "141.09699 43.82")):  # +5V, C34 to C35
    a, b = (turned(*map(float, c.split())) for c in (corner, opposite))
    old = f"(start {corner})\n\t\t(end {opposite})"
    assert old in board, corner
    board = board.replace(old, f"(start {b[0]:.6f} {b[1]:.6f})\n\t\t(end {a[0]:.6f} {a[1]:.6f})")
for at in ("141.03699 45.759842", "140.95699 45.04"):  # SCL and SDA vias
    x, y = turned(*map(float, at.split()))
    assert f"(at {at})" in board, at
    board = board.replace(f"(at {at})", f"(at {x:.6f} {y:.6f})")

# 3. IC4's small parts: mirrored left to right
x4, y4 = footprint("IC4")[2][:2]
for ref in OTHERS["IC4"]:
    x, y, angle = footprint(ref)[2]
    place(ref, 2 * x4 - x, y, 180 - angle)

# 4. both chips: the capacitor lanes and the fan-out
for chip, cx, cy, s in (("IC3", x3, y3 - UP, -1), ("IC4", x4, y4, 1)):
    for ref, (x, y, angle) in LANES[chip].items():
        place(ref, cx + s * x, cy + s * y, angle + (180 if s < 0 else 0))
    fan_out(chip, cx, cy, s)

BOARD.write_text(board)
