# The left half becomes the exact mirror of the right half, for the 20 parts that were a little off.
#   Each left part goes to the mirror place and mirror angle of its right part. The centre of the pads is what is mirrored.
#   Copper moves with the part: each via and each trace end that is near a pad of the part, on the net of that pad.
#   Not touched: the LED and diode of the key and latch cells (same on both halves, as in the mock), and the centre electronics.
# Run 20261228T1100 first. Save the board and close KiCad first. Commit first: git is the undo.
import math
import re
from pathlib import Path

BOARD = Path(__file__).parents[2] / "v1-electronics/slack.kicad_pcb"
pcb = BOARD.read_text()
MIRROR_X = 192.3245  # the line between the two halves
NEAR = 3.5  # mm: copper this close to a pad of a part moves with the part
PAIRS = {  # left part: its right part
    # left scroll wheel: 0.04 mm and 0.001 degrees off
    "H1-RE3": "H2-RE3", "H1-LED27": "H2-LED28", "H1-D27": "H2-D28", "encoder cap L": "encoder cap R", "switch cap L": "switch cap R",
    "C17": "C20", "C18": "C19", "R3": "R37", "R33": "R39", "R34": "R40", "R36": "R38",
    # filter of a top encoder: 0.02 mm off
    "R1": "R7", "R2": "R8", "R4": "R6", "R35": "R5", "C1": "C4", "C2": "C3",
    # top encoder diodes: the right ones moved 0.35 mm in the fan-out work
    "H1-DRE1": "H2-DRE1", "H1-DRE2": "H2-DRE2",
    "C52": "C51",  # 0.13 mm off
}


def parts(text):
    """name: [block, x, y, angle, [(u, v, net) of each pad]]"""
    out = {}
    for block in re.findall(r"\n\t\(footprint [\s\S]*?\n\t\)", text):
        ref = re.search(r'"Reference" "([^"]*)"', block).group(1)
        x, y, angle = re.search(r"\(at (\S+) (\S+?)(?: (\S+))?\)", block).groups()
        if ref == "REF**":  # the wheel caps have no reference: name them by footprint and side
            ref = block.split('"')[1].split("_")[-2] + " cap " + ("L" if float(x) < MIRROR_X else "R")
        pads = []
        for pad in re.findall(r"\n\t\t\(pad [\s\S]*?\n\t\t\)", block):
            net = re.search(r'\(net "([^"]*)"\)', pad)
            u, v = re.search(r"\(at (\S+) (\S+?)[ )]", pad).groups()
            pads.append((float(u), float(v), net.group(1) if net else ""))
        out[ref] = [block, float(x), float(y), float(angle or 0), pads]
    return out


def to_board(part, u, v):  # a place measured from a part -> a place on the board
    a = math.radians(part[3])
    return part[1] + u * math.cos(a) + v * math.sin(a), part[2] - u * math.sin(a) + v * math.cos(a)


def to_part(part, x, y):  # a place on the board -> the same place measured from a part
    a = math.radians(part[3])
    return (x - part[1]) * math.cos(a) - (y - part[2]) * math.sin(a), (x - part[1]) * math.sin(a) + (y - part[2]) * math.cos(a)


def centre(part):  # the centre of the pads, measured from the part
    pads = part[4]
    return sum(u for u, v, net in pads) / len(pads), sum(v for u, v, net in pads) / len(pads)


old = parts(pcb)
new = {}
for left, right in PAIRS.items():
    L, R = old[left], old[right]
    angle = L[3] - ((L[3] + R[3] + 90) % 180 - 90)  # mirror angles add up to 0 or 180
    rx, ry = to_board(R, *centre(R))
    cx, cy = to_board([None, 0, 0, angle], *centre(L))
    new[left] = [None, 2 * MIRROR_X - rx - cx, ry - cy, angle, L[4]]

# 1. the copper that goes with the parts
pads = {}  # net: [(x, y, part)] of every pad on the board
for ref, part in old.items():
    for u, v, net in part[4]:
        pads.setdefault(net, []).append((*to_board(part, u, v), ref))


def with_its_part(item):
    net = re.search(r'\(net "([^"]*)"\)', item)

    def point(m):
        p = float(m.group(2)), float(m.group(3))
        distance, ref = min(((math.dist(p, q[:2]), q[2]) for q in pads.get(net.group(1), [])), default=(99, None))
        if distance > NEAR or ref not in PAIRS:
            return m.group(0)
        return "(%s %.6f %.6f)" % (m.group(1), *to_board(new[ref], *to_part(old[ref], *p)))

    return re.sub(r"\((start|end|at) (\S+) (\S+)\)", point, item) if net else item


pcb = re.sub(r"\n\t\((?:segment|via)\n[\s\S]*?\n\t\)", lambda m: with_its_part(m.group(0)), pcb)

# 2. the parts
for left in PAIRS:
    block, x, y, angle = old[left][0], *new[left][1:4]
    turn, first = angle - old[left][3], [True]

    def place(m):  # the first "at" is the part itself, the others are its pads and texts
        if first[0]:
            first[0] = False
            return f"(at {x:.6f} {y:.6f} {angle:g})"
        return m.group(0) if not turn else f"(at {m.group(1)} {m.group(2)} {float(m.group(3) or 0) + turn:g})"

    pcb = pcb.replace(block, re.sub(r"\(at (\S+) (\S+?)(?: (\S+))?\)", place, block), 1)

BOARD.write_text(pcb)
print(f"{len(PAIRS)} parts mirrored")
