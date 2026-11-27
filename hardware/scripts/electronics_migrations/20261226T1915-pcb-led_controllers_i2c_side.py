# LED controllers IC3 and IC4: fans out the I2C side (pins 35 to 48) on slack.kicad_pcb.
# IC4's small parts on that side take the same places as IC3's, because C33 was in front of the SDA and SCL pins.
# Everything is drawn for IC3, in mm from the centre of the chip. IC4 is the same, turned 180 degrees.
# Close the board in KiCad first. Git is the undo. Run it once.
import re
import uuid
from pathlib import Path

BOARD = Path(__file__).parents[2] / "v1-electronics/slack.kicad_pcb"

TWINS = {"C32": "C35", "C31": "C34", "C33": "C36", "R46": "R42", "R47": "R43"}  # IC4's part: its twin on IC3
OLD_VIAS = ("149.91699 42.28", "149.83699 41.560158")  # IC3's loose SDA and SCL vias (0.5/0.2)

# chip pin that gives the net: (trace width, points)
TRACES = [
    (41, 0.127, [(2.95, 0.6), (3.55, 0.6), (3.95, 0.2), (4.9, 0.2)]),                      # SDA
    (42, 0.127, [(2.95, 0.2), (3.45, 0.2), (4.05, -0.4)]),                                # SCL
    (45, 0.127, [(2.95, -1.0), (4.85, -1.0)]),                                            # interrupt
    (46, 0.127, [(2.95, -1.4), (3.85, -1.4), (4.05, -1.6), (9.43, -1.6)]),                # shutdown, to its resistor
    (47, 0.127, [(2.95, -1.8), (3.45, -1.8), (3.85, -2.2), (8.15, -2.2), (9.45, -3.5)]),  # I2C reset, to its resistor
    (40, 0.127, [(2.95, 1.0), (4.05, 1.0), (4.25, 0.8)]),                                 # sync
    (39, 0.2, [(2.95, 1.4), (6.05, 1.4), (6.05, -0.22)]),                                 # V_REG0, to its capacitor
    (37, 0.2, [(2.95, 2.2), (4.76, 2.2)]),                                                # +5V, to its capacitors
    (38, 0.2, [(2.95, 1.8), (3.6, 1.8), (4.0, 2.2)]),
    (37, 0.6, [(4.76, 2.2), (7.45, 2.2)]),
    (35, 0.2, [(1.8, 2.95), (1.8, 4.06)]),                                                # R_EXT, to its resistor
    (43, 0.3, [(7.95, -0.22), (7.95, 0.95)]),                                             # ground of the small parts
    (43, 0.3, [(4.76, 3.16), (4.76, 3.95)]),
    (43, 0.3, [(6.22, 4.42), (6.22, 5.25)]),
    (43, 0.3, [(1.86, 4.7), (1.86, 5.5)]),
    (43, 0.3, [(11.3, -1.55), (12.2, -1.55)]),
    (43, 0.3, [(11.3, -3.5), (12.2, -3.5)]),
]
VIAS = [
    (41, 4.9, 0.2), (42, 4.05, -0.4), (45, 4.85, -1.0), (46, 4.05, -1.6), (40, 4.25, 0.8), (39, 6.05, 1.05), (37, 7.45, 2.2),
    (43, 7.95, 0.95), (43, 4.76, 3.95), (43, 6.22, 5.25), (43, 1.86, 5.5), (43, 12.2, -1.55), (43, 12.2, -3.5),
]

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


def fan_out(chip, s):
    """Adds the copper. s is 1 for IC3 and -1 for IC4 (turned 180 degrees)."""
    global board
    start, end, (cx, cy, _) = footprint(chip)
    net = {int(n): name for n, name in re.findall(r'\(pad "(\d+)" .*?\(net "([^"]*)"\)', board[start:end], re.S)}
    traces = list(TRACES)
    if net[44] == net[42]:  # IC4's address pin is tied to SCL
        traces.append((44, 0.127, [(2.95, -0.6), (3.85, -0.6), (4.05, -0.4)]))
    copper, ids = "", []

    def add(kind, body, pin):
        nonlocal copper
        ids.append(str(uuid.uuid4()))
        copper += f'\n\t({kind}{body}\n\t\t(net "{net[pin]}")\n\t\t(uuid "{ids[-1]}")\n\t)'

    xy = lambda x, y: f"{cx + s * x:.6f} {cy + s * y:.6f}"
    for pin, width, points in traces:
        for a, b in zip(points, points[1:]):
            add("segment", f'\n\t\t(start {xy(*a)})\n\t\t(end {xy(*b)})\n\t\t(width {width})\n\t\t(layer "F.Cu")', pin)
    for pin, x, y in VIAS:
        add("via", f'\n\t\t(at {xy(x, y)})\n\t\t(size 0.6)\n\t\t(drill 0.3)\n\t\t(layers "F.Cu" "B.Cu")', pin)

    # add the copper, and put it in the chip's group so that they move together
    own = re.search(r'\n\t\t\(uuid "([^"]*)"\)', board[start:end])[1]
    board = board[:end] + copper + board[end:]
    member = board.rindex(f'"{own}"') + len(own) + 2
    board = board[:member] + "".join(f' "{i}"' for i in ids) + board[member:]
    print(chip, "vias:", len(VIAS))


for at in OLD_VIAS:
    block = re.search(rf"\n\t\(via\n\t\t\(at {re.escape(at)}\)\n.*?\n\t\)", board, re.S)[0]
    board = board.replace(block, "")
    board = re.sub(rf'\s*"{re.search(r"uuid .([-0-9a-f]+)", block)[1]}"', "", board)  # its entry in the group

x3, y3, _ = footprint("IC3")[2]
x4, y4, _ = footprint("IC4")[2]
for ref, twin in TWINS.items():
    x, y, angle = footprint(twin)[2]
    place(ref, x4 - (x - x3), y4 - (y - y3), angle + 180)

fan_out("IC3", 1)
fan_out("IC4", -1)
BOARD.write_text(board)
