# Step 2 of the fan-out move: the 14 LEDs and diodes that are not in a key or latch cell get the fan-out of slack_mock.kicad_pcb.
#   They are at the 4 encoders, at the 2 scroll wheels and in the indicator pair.
#   1. The old vias and traces of each part are deleted.
#   2. H2-DRE1 and H2-DRE2 move 0.35 mm away from their LEDs. Without this, a via of the diode is too near a via of the LED
#      (KiCad rule: 0.5 mm between holes of different nets).
#   3. The mock's vias and front-side traces of each part are added, measured from the part itself.
#   4. The red, green and blue cathode traces are drawn as branches, as in step 1.
#   5. The groups of the encoders forget the deleted copper and take in the new copper, so each group still moves as one.
# Run step 1 first. Save the board and close KiCad first. Commit first: git is the undo. Run it once.
import math
import re
import uuid
from pathlib import Path

HW = Path(__file__).parents[2]
BOARD = HW / "v1-electronics/slack.kicad_pcb"
mock = (HW / "mocks/slack_mock.kicad_pcb").read_text()
main = BOARD.read_text()

LOOSE = ["H1-LED27", "H1-D27", "H2-LED28", "H2-D28",  # scroll wheels
         "H1-LED37", "H1-DRE1", "H1-LED38", "H1-DRE2", "H2-LED37", "H2-DRE1", "H2-LED38", "H2-DRE2",  # encoders
         "H1-LED39", "H2-LED39"]  # indicators
MOVE_AWAY = {"H2-DRE1": "H2-LED37", "H2-DRE2": "H2-LED38"}  # diode: the LED it moves 0.35 mm away from

FOOTPRINT = r"\n\t\(footprint [\s\S]*?\n\t\)"
COPPER = r"\n\t\((?:segment|via)\n[\s\S]*?\n\t\)"
GROUP = r"\n\t\(group [\s\S]*?\n\t\)"
PLACE = r"\((start|end|at) (\S+) (\S+)\)"
UUID = r'\(uuid "([^"]*)"\)'
NEAR = 3.5  # mm: fan-out copper of a part ends this close to a pad of the part, on the same net


def parts(text):
    """reference: [block, x, y, angle, uuid, [(pad, u, v, net)]]"""
    out = {}
    for block in re.findall(FOOTPRINT, text):
        ref = re.search(r'"Reference" "([^"]*)"', block).group(1)
        x, y, angle = re.search(r"\(at (\S+) (\S+?)(?: (\S+))?\)", block).groups()
        pads = []
        for pad in re.findall(r"\n\t\t\(pad [\s\S]*?\n\t\t\)", block):
            net = re.search(r'\(net "([^"]*)"\)', pad)
            u, v = re.search(r"\(at (\S+) (\S+?)[ )]", pad).groups()
            if net:
                pads.append((re.search(r'\(pad "([^"]*)"', pad).group(1), float(u), float(v), net.group(1)))
        out[ref] = [block, float(x), float(y), float(angle or 0), re.search(UUID, block).group(1), pads]
    return out


def to_board(part, u, v):  # a place measured from a part -> a place on the board
    a = math.radians(part[3])
    return part[1] + u * math.cos(a) + v * math.sin(a), part[2] - u * math.sin(a) + v * math.cos(a)


def to_part(part, x, y):  # a place on the board -> the same place measured from a part
    a = math.radians(part[3])
    return (x - part[1]) * math.cos(a) - (y - part[2]) * math.sin(a), (x - part[1]) * math.sin(a) + (y - part[2]) * math.cos(a)


def pads_by_net(board):
    """net: [(x, y, reference)] for every pad on the board"""
    out = {}
    for ref, part in board.items():
        for _, u, v, net in part[5]:
            out.setdefault(net, []).append((*to_board(part, u, v), ref))
    return out


def owner(item, pads):
    """(the part this via or trace belongs to, or None; its net; its points)
    It belongs to a part when, for each of its ends, the nearest pad of the same net is a pad of that part, not more than NEAR away."""
    net = re.search(r'\(net "([^"]*)"\)', item).group(1)
    points = [(float(x), float(y)) for _, x, y in re.findall(PLACE, item)]
    nearest = [min((math.dist(p, q[:2]), q[2]) for q in pads[net]) for p in points] if net in pads else [(99, None)]
    one_part = len({ref for _, ref in nearest}) == 1 and max(d for d, _ in nearest) <= NEAR
    return (nearest[0][1] if one_part else None), net, points


def trace(points, width, net):
    return "".join(f'\n\t(segment\n\t\t(start {a[0]:.6f} {a[1]:.6f})\n\t\t(end {b[0]:.6f} {b[1]:.6f})\n\t\t(width {width})\n'
                   f'\t\t(layer "F.Cu")\n\t\t(net "{net}")\n\t\t(uuid "")\n\t)' for a, b in zip(points, points[1:]) if a != b)


def branch(v, U, V):
    """Cathode trace, measured from the LED: from the pad at (0.38, v) to its via at (U, V)."""
    rise = abs(V - v)
    if rise < 0.02:  # the via is in line with the pad: one straight trace
        return [(0.38, v), (U, V)]
    start = 0.95 if abs(v) < 0.01 else 0.6  # where the 45 degree part starts
    if start + rise > U:  # no room for a straight end: the 45 degree part ends under the via
        start, rise = 0.6, max(U - 0.6, 0)
    return [(0.38, v), (start, v), (start + rise, v + math.copysign(rise, V - v)), (U, V)]


M, N = parts(mock), parts(main)
added = {ref: [] for ref in LOOSE}  # part: the uuids of its new vias and traces


def fresh(copper, ref):  # give copied or drawn copper new uuids, and remember them for the group of the part
    def one(_):
        added[ref].append(str(uuid.uuid4()))
        return f'(uuid "{added[ref][-1]}")'
    return re.sub(UUID, one, copper)


# 1. delete the old vias and traces of the 14 parts
main_pads = pads_by_net(N)
old = [item for item in re.findall(COPPER, main) if owner(item, main_pads)[0] in LOOSE]
gone = {re.search(UUID, item).group(1) for item in old}
for item in old:
    main = main.replace(item, "", 1)

# 2. the two right encoder diodes move 0.35 mm away from their LEDs
for diode, led in MOVE_AWAY.items():
    d, l = N[diode], N[led]
    step = 0.35 / math.dist(d[1:3], l[1:3])
    x, y = d[1] + (d[1] - l[1]) * step, d[2] + (d[2] - l[2]) * step
    moved = re.sub(r"\(at [\d.-]+ [\d.-]+", f"(at {x:.6f} {y:.6f}", d[0], count=1)
    main = main.replace(d[0], moved, 1)
    d[:3] = [moved, x, y]

# 3. copy the mock's vias and front traces of each part; 4. the red, green and blue traces come back as branches
mock_pads = pads_by_net(M)
new = ""
for item in re.findall(COPPER, mock):
    ref, net, points = owner(item, mock_pads)
    is_trace = "(segment" in item
    if ref not in LOOSE or (is_trace and '(layer "F.Cu")' not in item):
        continue
    rgb = {n: v for pad, u, v, n in M[ref][5] if pad in ("1", "2", "3")} if "LED" in ref else {}  # cathode net: where its pad is
    if is_trace and net in rgb:
        continue  # the mock's own cathode trace: a branch replaces it
    on_main = lambda m: "(%s %.6f %.6f)" % (m.group(1), *to_board(N[ref], *to_part(M[ref], float(m.group(2)), float(m.group(3)))))
    new += fresh(re.sub(PLACE, on_main, item), ref)
    if not is_trace and net in rgb:  # the via of a red, green or blue cathode
        U, V = to_part(M[ref], *points[0])
        shape = branch(rgb[net], round(U, 3), round(V, 3))
        via = to_board(N[ref], U, V)  # the trace ends exactly on the via
        new += fresh(trace([to_board(N[ref], u, v) for u, v in shape[:-1]] + [via], 0.127, net), ref)

at = main.index("\n\t(segment\n")
main = main[:at] + new + main[at:]

# 5. groups: forget the deleted copper, take in the new copper of the parts that are in the group
for group in re.findall(GROUP, main):
    members = re.search(r"\(members[^)]*\)", group).group(0)
    before = re.findall(r'"([^"]+)"', members)
    after = [u for u in before if u not in gone] + [u for ref in LOOSE if N[ref][4] in before for u in added[ref]]
    if after != before:
        main = main.replace(group, group.replace(members, "(members " + " ".join(f'"{u}"' for u in after) + ")"), 1)

BOARD.write_text(main)
print(f"{len(old)} old vias and traces deleted, {new.count('(via')} vias and {new.count('(segment')} traces added, {len(MOVE_AWAY)} diodes moved")
