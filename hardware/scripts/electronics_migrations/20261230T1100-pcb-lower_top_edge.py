"""Lower the top edge to 17.5 mm and put the top centre on the grid under it.

1. New top outline, the same on both halves: one straight outer line, one lower step over the gap
   between two key columns, and the slant beside the screw holes H1 and H2.
2. Each chip group moves to its new place on the 0.5 mm grid, with its copper and its labels.
   The USB, V_BUS and +5V tracks that are in no group move with U1.
3. H1, H2 and H15 move with the edge.

All places are in mm from the grid origin. Save the board and close KiCad first.
Commit first: git is the undo. Run it one time only.
"""
import math
import pathlib
import re

BOARD = pathlib.Path(__file__).resolve().parents[2] / "v1-electronics" / "slack.kicad_pcb"
OX, OY = 192.3245, 15.8595  # grid origin
CORNERS = [  # right half, from the centre: x, y, radius
    (0, 17.5, 0), (82.27, 17.5, 6), (88.5, 21.86, 6), (105.69, 18.83, 2), (106.58, 23.91, 2), (127.444, 20.227, 0)]
GROUPS = {  # group: mm to the right, mm down. U1 is first: J1, SW84, J3 and D90 are also inside its group
    "c3d723d9": (0.2004, 3.5),  # U1
    "5e767115": (0.2004, 3.5),  # J1
    "51f20fb3": (0.2004, 3.5),  # SW84
    "04743429": (0.2004, 3.5212),  # J3
    "75645eb7": (0.2004, 3.5212),  # D90
    "e312441d": (-0.2468, 3.5486),  # IC1
    "7105132d": (-0.0813, 3.5486),  # Q1
    "ee6ec657": (0.05, 3.5486),  # IC2 and J2
    "c4d1bcf4": (0.2789, 0.4082),  # IC3
    "93c79aed": (0.2004, 3.0212),  # IC4
}
PARTS = {"H1": (0.0104, 17.4873), "H2": (-0.0106, 17.4873), "H15": (0.0004, 17.5595), "SW83": (0.2004, 0.29)}
U1, J3, IC1, IC2, IC4 = (GROUPS[g] for g in ("c3d723d9", "04743429", "e312441d", "ee6ec657", "93c79aed"))
s = BOARD.read_text()
items = re.compile(r"\n\t\((\w+)[\s\S]*?\n\t\)(?=\n)")
uuid = lambda block: (re.search(r'\n\t\t\(uuid "([^"]+)"', block) or [0, ""])[1]

# 1. outline
def arc(a, b, c, r):
    """Rounded corner at b: start, middle and end."""
    unit = lambda p: ((p[0] - b[0]) / math.dist(p, b), (p[1] - b[1]) / math.dist(p, b))
    (ux, uy), (vx, vy) = unit(a), unit(c)
    half = math.acos(ux * vx + uy * vy) / 2
    t, far = r / math.tan(half), r / math.sin(half) - r
    mx, my = ux + vx, uy + vy
    k = far / math.hypot(mx, my)
    return [(b[0] + ux * t, b[1] + uy * t), (b[0] + mx * k, b[1] + my * k), (b[0] + vx * t, b[1] + vy * t)]


arcs = [arc(a[:2], b[:2], c[:2], b[2]) for a, b, c in zip(CORNERS, CORNERS[1:], CORNERS[2:])]
text = lambda pts: "\n\t\t\t(arc" + "".join(
    f"\n\t\t\t\t({n} {x + OX:.6f} {y + OY:.6f})" for n, (x, y) in zip(("start", "mid", "end"), pts)) + "\n\t\t\t)"
right = "".join(text(a) for a in arcs)
left = "".join(text([(-x, y) for x, y in reversed(a)]) for a in reversed(arcs))


def outline(m):
    if m[1] != "gr_poly" or '"Edge.Cuts"' not in m[0]:
        return m[0]
    old = re.compile(r"\n\t\t\t\(arc\s+\(start (\S+) (\S+)\)[\s\S]*?\n\t\t\t\)")
    top = lambda a: "" if abs(float(a[1]) - OX) < 127.5 and float(a[2]) - OY < 20.3 else a[0]
    head, body = old.sub(top, m[0]).split("\n\t\t(pts", 1)
    points, tail = body.split("\n\t\t)", 1)
    return f"{head}\n\t\t(pts{right}{points}{left}\n\t\t){tail}"  # the list starts at the top, right of the centre


# 2 and 3. moves
move = {}
for group, d in GROUPS.items():
    block = next(m[0] for m in items.finditer(s) if m[1] == "group" and uuid(m[0]).startswith(group))
    move.update(dict.fromkeys(re.findall(r'"([0-9a-f-]{36})"', block.split("(members")[1]), d))


def shift(m):
    kind, block = m[1], m[0]
    if kind in ("group", "setup"):
        return block
    d = move.get(uuid(block))
    first = re.search(r"\((?:at|start|xy) (\S+) ([^\s)]+)", block)
    if kind == "footprint":
        d = PARTS.get(re.search(r'"Reference" "([^"]*)"', block)[1], d)
    elif not d and first:
        x, y = float(first[1]) - OX, float(first[2]) - OY
        if kind == "zone" and "teardrop" in block:
            d = IC1 if x < 0 else IC4 if x > 30 else U1 if y < 35 else IC2
        elif kind in ("segment", "via") and 0 < x < 30 and 15 < y < 41:
            d = J3 if '"+5V"' in block else U1  # the +5V track passes close to J3
    if not d:
        return block
    point = r"\((at|start|end|mid|center|xy) (-?[\d.]+) (-?[\d.]+)"
    new = lambda p: f"({p[1]} {float(p[2]) + d[0]:.6f} {float(p[3]) + d[1]:.6f}"
    if kind != "footprint":
        return re.sub(point, new, block)
    # in a footprint, only the first place and the keep-out zones are on the board
    block = re.sub(point, new, block, count=1)
    return re.sub(r"\n\t\t\(zone\n[\s\S]*?\n\t\t\)", lambda z: re.sub(point, new, z[0]), block)


BOARD.write_text(items.sub(outline, items.sub(shift, s)))
