# Step 1 of the fan-out move: the 70 key and latch cells of slack.kicad_pcb get the fan-out of slack_mock.kicad_pcb.
#   A cell is a key switch or a latch with its LED and its diode.
#   1. The old vias and traces of the cell are deleted.
#   2. The LED and the diode go to the place they have in the mock, measured from their switch.
#   3. The vias and front-side traces of the mock cell are added, measured from the switch.
#      A trace with a loose end is not copied: it is what remains of hand routing in the mock, not fan-out.
#   4. The red, green and blue cathode traces are drawn as branches: out of the pad, 45 degrees, straight into the via.
# Save the board and close KiCad first. Commit first: git is the undo. Run it once.
import math
import re
import uuid
from pathlib import Path

HW = Path(__file__).parents[2]
BOARD = HW / "v1-electronics/slack.kicad_pcb"
mock = (HW / "mocks/slack_mock.kicad_pcb").read_text()
main = BOARD.read_text()

FOOTPRINT = r"\n\t\(footprint [\s\S]*?\n\t\)"
COPPER = r"\n\t\((?:segment|via)\n[\s\S]*?\n\t\)"
PLACE = r"\((start|end|at) (\S+) (\S+)\)"
NEAR = 3.5  # mm: fan-out copper has one end this close to a pad of its own net, and the other end not more than twice as far


def parts(text):
    """reference: [block, x, y, angle, footprint name, {pad: (u, v, net)}]"""
    out = {}
    for block in re.findall(FOOTPRINT, text):
        ref = re.search(r'"Reference" "([^"]*)"', block).group(1)
        x, y, angle = re.search(r"\(at (\S+) (\S+)(?: (\S+))?\)", block).groups()
        pads = {}
        for pad in re.findall(r"\n\t\t\(pad [\s\S]*?\n\t\t\)", block):
            net = re.search(r'\(net "([^"]*)"\)', pad)
            u, v = re.search(r"\(at (\S+) (\S+?)[ )]", pad).groups()
            if net:
                pads.setdefault(re.search(r'\(pad "([^"]*)"', pad).group(1), (float(u), float(v), net.group(1)))
        out[ref] = [block, float(x), float(y), float(angle or 0), block.split('"')[1], pads]
    return out


def to_board(part, u, v):  # a place measured from a part -> a place on the board
    a = math.radians(part[3])
    return part[1] + u * math.cos(a) + v * math.sin(a), part[2] - u * math.sin(a) + v * math.cos(a)


def to_part(part, x, y):  # a place on the board -> the same place measured from a part
    a = math.radians(part[3])
    return (x - part[1]) * math.cos(a) - (y - part[2]) * math.sin(a), (x - part[1]) * math.sin(a) + (y - part[2]) * math.cos(a)


def cells(board):
    """switch or latch: [its LED, its diode]"""
    out = {}
    for ref, part in board.items():
        half, number = ref[:3], ref[5:] if ref[3:5] == "SW" else ref[4:]
        if "Cherry_ULP" in part[4]:
            out[ref] = [half + "LED" + number, half + "D" + number]
        elif "SS3235" in part[4] or "BTSA" in part[4]:
            out[ref] = [half + "LED" + str(30 + int(number)), half + "DL" + number]
    return out


def cell_pads(board):  # (x, y, net, switch) of every pad in every cell
    return [(*to_board(board[r], u, v), net, switch) for switch, pair in cells(board).items() for r in [switch] + pair for u, v, net in board[r][5].values()]


def owner(item, pads):
    """(switch whose cell this via or trace belongs to, or None; its net; its points)"""
    net = re.search(r'\(net "([^"]*)"\)', item).group(1)
    points = [(float(x), float(y)) for _, x, y in re.findall(PLACE, item)]
    same = [q for q in pads if q[2] == net]
    if not same:
        return None, net, points
    nearest = [min((math.dist(p, q[:2]), q[3]) for q in same) for p in points]
    return (min(nearest)[1] if min(nearest)[0] <= NEAR and max(nearest)[0] <= 2 * NEAR else None), net, points


def trace(points, width, net):
    return "".join(f'\n\t(segment\n\t\t(start {a[0]:.6f} {a[1]:.6f})\n\t\t(end {b[0]:.6f} {b[1]:.6f})\n\t\t(width {width})\n'
                   f'\t\t(layer "F.Cu")\n\t\t(net "{net}")\n\t\t(uuid "{uuid.uuid4()}")\n\t)' for a, b in zip(points, points[1:]) if a != b)


def branch(v, U, V, late=False):
    """Cathode trace, measured from the LED: from the pad at (0.38, v) to its via at (U, V)."""
    rise = abs(V - v)
    if rise < 0.02:  # the via is in line with the pad: one straight trace
        return [(0.38, v), (U, V)]
    start = 1.6 if late else 0.95 if abs(v) < 0.01 else 0.6  # where the 45 degree part starts
    if start + rise > U:  # no room for a straight end: the 45 degree part ends under the via
        start, rise = 0.6, max(U - 0.6, 0)
    return [(0.38, v), (start, v), (start + rise, v + math.copysign(rise, V - v)), (U, V)]


M, N = parts(mock), parts(main)
mock_pads, main_pads = cell_pads(M), cell_pads(N)
MOCK_DRIVERS = [M["IC3"][1:3], M["IC4"][1:3]]  # where the LED drivers are in the mock
LOOSE_VIA = "(at 233.60032 158.031088)"  # an old via under H2-SW26 that touches nothing

# 1. delete the old vias and traces of the cells
old = [item for item in re.findall(COPPER, main) if owner(item, main_pads)[0] or LOOSE_VIA in item]
assert any(LOOSE_VIA in item for item in old), "the loose via moved"
for item in old:
    main = main.replace(item, "", 1)

# 2. move each LED and diode to its place in the mock, measured from the switch
for switch, pair in cells(N).items():
    for ref in pair:
        block, angle = N[ref][0], (M[ref][3] - M[switch][3] + N[switch][3]) % 360
        x, y = to_board(N[switch], *to_part(M[switch], M[ref][1], M[ref][2]))
        turn, first = angle - N[ref][3], [True]

        def place(m):  # the first "at" is the part itself, the others are its pads and texts
            if first[0]:
                first[0] = False
                return f"(at {x:.6f} {y:.6f} {angle:g})"
            return f"(at {m.group(1)} {m.group(2)} {(float(m.group(3) or 0) + turn) % 360:g})"

        moved = re.sub(r"\(at (\S+) (\S+?)(?: (\S+))?\)", place, block)
        main = main.replace(block, moved, 1)
        N[ref][:4] = [moved, x, y, angle]

# 3. the mock's vias and front traces of the cells
rgb = {part[5][pad][2] for part in M.values() if "LTSTFC" in part[4] for pad in "123"}  # the nets of all red, green and blue cathodes
copper = []  # (text, switch, net, points, is it a trace) of each via and trace to copy
for item in re.findall(COPPER, mock):
    switch, net, points = owner(item, mock_pads)
    is_trace = "(segment" in item
    if not switch or (is_trace and '(layer "F.Cu")' not in item):
        continue
    if min(math.dist(points[0], driver) for driver in MOCK_DRIVERS) < 6.5:
        continue  # fan-out of the mock's LED drivers, not of a cell
    if is_trace and net in rgb and "(width 0.127)" in item:
        continue  # the mock's own cathode trace: a branch replaces it
    copper.append((item, switch, net, points, is_trace))


def loose(c):
    """True for a trace with an end that touches no pad, via or other trace of its cell."""
    if not c[4]:
        return False
    places = [q[:2] for q in mock_pads if q[3] == c[1]] + [q for o in copper if o is not c and o[1] == c[1] for q in o[3]]
    return any(min(math.dist(p, q) for q in places) > 0.01 for p in c[3])


while any(map(loose, copper)):  # until no loose end is left
    copper = [c for c in copper if not loose(c)]

# 4. write them on the main board, measured from the switch. The red, green and blue traces come back as branches.
new = ""
for item, switch, net, points, is_trace in copper:
    on_main = lambda m: "(%s %.6f %.6f)" % (m.group(1), *to_board(N[switch], *to_part(M[switch], float(m.group(2)), float(m.group(3)))))
    new += re.sub(r'\(uuid "[^"]*"\)', f'(uuid "{uuid.uuid4()}")', re.sub(PLACE, on_main, item))
    if not is_trace and net in rgb:  # the via of a red, green or blue cathode
        led = cells(M)[switch][0]
        pad = [pad for pad in "123" if M[led][5][pad][2] == net][0]
        U, V = to_part(M[led], *points[0])
        if math.hypot(U, V) <= NEAR:
            shape = branch(M[led][5][pad][1], round(U, 3), round(V, 3), late=(led, pad) == ("H2-LED32", "1"))
            via = to_board(N[switch], *to_part(M[switch], *points[0]))  # the trace ends exactly on the via
            new += trace([to_board(N[led], u, v) for u, v in shape[:-1]] + [via], 0.127, net)

at = main.index("\n\t(segment\n")
BOARD.write_text(main[:at] + new + main[at:])
print(f"{len(old)} old vias and traces deleted, {new.count('(via')} vias and {new.count('(segment')} traces added")
