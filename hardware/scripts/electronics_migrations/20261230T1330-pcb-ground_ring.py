# /// script
# dependencies = ["shapely"]
# ///
"""Add the bare ground ring, its vias, the screw hole joints and the plated edge copper to slack.kicad_pcb.

Adds only, nothing on the board moves: 4 DGND shapes (one per copper layer) and the vias, in the group "Ground ring".
To undo: delete that group.

Save and close KiCad, commit, then run once:  uv run 20261230T1330-pcb-ground_ring.py
"""
import math, re, uuid
from pathlib import Path
from shapely import LineString, Point, Polygon, box, line_merge, unary_union

BOARD = Path(__file__).parents[2] / "v1-electronics" / "slack.kicad_pcb"
OX, OY = 192.3245, 15.8595  # start point of the grid; every place below is in mm from here

OPEN = 27  # no ring from x = -27 to 27: antenna, SW83, J1
IN, OUT, PAST = 1.3, 0.3, 0.5  # ring: 0.3 to 1.3 mm inside the edge; plated edge: copper 0.5 mm past it
VIA_LINE, VIA_STEP = 0.8, 5
JOINTS = "H1 H2 H3 H4 H5 H6 H9 H10 H11 H12".split()  # the screw holes near the edge
PAD, CURVE = 2.2, 3  # radius of a hole pad, radius of the joint curves
TABS = [(0, 170.45)] + [(k * x, y) for x, y in [(94.8, 20.8), (141.5, 17.8), (162.0, 64.8), (152.9, 111.8), (112.7, 137.8), (57.6, 153.0)] for k in (1, -1)]  # 5 mm gaps in the plated edge

s = BOARD.read_text()
assert '"Ground ring"' not in s, "the ring is already on the board"


def arc(a, m, b, n=24):
    """Points on the arc from a through m to b."""
    (ax, ay), (bx, by) = [(p[0] - m[0], p[1] - m[1]) for p in (a, b)]
    d, p, q = 2 * (ax * by - ay * bx), ax * ax + ay * ay, bx * bx + by * by
    cx, cy = m[0] + (by * p - ay * q) / d, m[1] + (ax * q - bx * p) / d
    t0, t1, t2 = (math.atan2(p[1] - cy, p[0] - cx) for p in (a, m, b))
    turn = (t2 - t0) % math.tau
    turn -= math.tau * ((t1 - t0) % math.tau > turn)
    r = math.dist(a, (cx, cy))
    return [(cx + r * math.cos(t0 + turn * i / n), cy + r * math.sin(t0 + turn * i / n)) for i in range(n + 1)]


# the board outline: arcs, joined by straight lines
outline = next(p for p in re.findall(r"\n\t\(gr_poly[\s\S]*?\n\t\)", s) if '"Edge.Cuts"' in p)
pts = [(float(x) - OX, float(y) - OY) for x, y in re.findall(r"\((?:start|mid|end) (\S+) ([^)]+)\)", outline)]
edge = Polygon([p for i in range(0, len(pts), 3) for p in arc(*pts[i : i + 3])])

# the copper
opening = box(-OPEN, 0, OPEN, 40)
ring = edge.buffer(-OUT).difference(edge.buffer(-IN)).difference(opening)
plated = edge.buffer(PAST).difference(edge.buffer(-OUT - 0.01)).difference(unary_union([opening] + [Point(t).buffer(2.5) for t in TABS]))
joints = []
for name in JOINTS:
    block = next(f for f in re.findall(r"\n\t\(footprint [\s\S]*?\n\t\)", s) if f'"Reference" "{name}"' in f)
    x, y = map(float, re.search(r"\n\t\t\(at (\S+) ([^\s)]+)", block).groups())
    hole = Point(x - OX, y - OY)
    near = ring.intersection(hole.buffer(16)).union(hole.buffer(PAD))
    joint = near.buffer(CURVE).buffer(-CURVE)  # grow, then shrink: this leaves curves in the inside corners
    joints.append(Polygon(joint.exterior).intersection(edge.buffer(-OUT)))  # exterior only: solid to the board corner
copper = unary_union([ring, plated] + joints).simplify(0.01)
assert copper.geom_type == "Polygon" and not copper.interiors

line = LineString(edge.buffer(-VIA_LINE).exterior.coords).difference(opening)
line = line_merge(line)
n = round((line.length - 1) / VIA_STEP)
vias = [line.interpolate(0.5 + (line.length - 1) * i / n) for i in range(n + 1)]

# write
ids = []
def new_id():
    ids.append(str(uuid.uuid4()))
    return ids[-1]

xy = " ".join(f"(xy {x + OX:.4f} {y + OY:.4f})" for x, y in copper.exterior.coords[:-1])
new = ""
for layers in ('layers "F.Cu" "F.Mask"', 'layers "B.Cu" "B.Mask"', 'layer "In1.Cu"', 'layer "In2.Cu"'):
    new += f'\n\t(gr_poly\n\t\t(pts\n\t\t\t{xy}\n\t\t)\n\t\t(stroke\n\t\t\t(width 0)\n\t\t\t(type solid)\n\t\t)\n\t\t(fill yes)\n\t\t({layers})\n\t\t(net "DGND")\n\t\t(uuid "{new_id()}")\n\t)'
for v in vias:
    new += f'\n\t(via\n\t\t(at {v.x + OX:.4f} {v.y + OY:.4f})\n\t\t(size 0.6)\n\t\t(drill 0.3)\n\t\t(layers "F.Cu" "B.Cu")\n\t\t(net "DGND")\n\t\t(uuid "{new_id()}")\n\t)'
members = " ".join(f'"{i}"' for i in ids)
new += f'\n\t(group "Ground ring"\n\t\t(uuid "{uuid.uuid4()}")\n\t\t(members {members})\n\t)'

at = s.index("\n\t(embedded_fonts") if "\n\t(embedded_fonts" in s else s.rindex("\n)")
BOARD.write_text(s[:at] + new + s[at:])
print(len(vias), "vias,", len(copper.exterior.coords), "points in the ring")
