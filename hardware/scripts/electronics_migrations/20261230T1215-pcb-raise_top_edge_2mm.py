"""Raise the flat top edge by 2 mm, from 17.5 to 15.5 mm below the grid origin.

1. The flat top goes up and the slants beside it get longer. The second steps and the outer lines stay.
2. U1, J1, SW84, J3, D90, SW83, H1 and H2 go up 2 mm with the edge, with their copper and labels.
   The lower end of the V_BUS track to the charger stays, so that track gets 2 mm longer.
3. IC3 goes back up to the 0.5 mm grid. IC4 and the power row stay.

Save the board and close KiCad first. Commit first: git is the undo. Run it one time only.
"""
import math
import pathlib
import re

BOARD = pathlib.Path(__file__).resolve().parents[2] / "v1-electronics" / "slack.kicad_pcb"
OX, OY = 192.3245, 15.8595  # grid origin
UP = (0, -2)
GROUPS = {"c3d723d9": UP, "5e767115": UP, "51f20fb3": UP, "04743429": UP, "75645eb7": UP,  # U1, J1, SW84, J3, D90
          "c4d1bcf4": (0.075, -1.7271)}  # IC3
HOLES = "H1", "H2"
V_BUS_END = "216.324533 58.8383"
s = BOARD.read_text()
items = re.compile(r"\n\t\((\w+)[\s\S]*?\n\t\)(?=\n)")
uuid = lambda block: (re.search(r'\n\t\t\(uuid "([^"]+)"', block) or [0, ""])[1]

# 1. outline: the two arcs of each slant. Flat corner (79.42, 15.5) and low corner (88.5, 21.86), radius 6
def arc(a, b, c, r=6):
    """Rounded corner at b: start, middle and end."""
    unit = lambda p: ((p[0] - b[0]) / math.dist(p, b), (p[1] - b[1]) / math.dist(p, b))
    (ux, uy), (vx, vy) = unit(a), unit(c)
    half = math.acos(ux * vx + uy * vy) / 2
    t, k = r / math.tan(half), (r / math.sin(half) - r) / math.hypot(ux + vx, uy + vy)
    return [(b[0] + ux * t, b[1] + uy * t), (b[0] + (ux + vx) * k, b[1] + (uy + vy) * k), (b[0] + vx * t, b[1] + vy * t)]


flat, low, step = (79.42, 15.5), (88.5, 21.86), (105.69, 18.83)
slant = [arc((0, 15.5), flat, low), arc(flat, low, step)]


def outline(m):
    if m[1] != "gr_poly" or '"Edge.Cuts"' not in m[0]:
        return m[0]

    def swap(a):
        x, y = float(a[1]) - OX, float(a[2]) - OY
        if not (76 < abs(x) < 93 and y < 25):
            return a[0]
        pts = slant[abs(x) > 84]
        pts = pts if x > 0 else [(-p, q) for p, q in reversed(pts)]
        return "\n\t\t\t(arc" + "".join(f"\n\t\t\t\t({n} {p + OX:.6f} {q + OY:.6f})" for n, (p, q) in zip(("start", "mid", "end"), pts)) + "\n\t\t\t)"

    return re.sub(r"\n\t\t\t\(arc\s+\(start (\S+) (\S+)\)[\s\S]*?\n\t\t\t\)", swap, m[0])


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
        d = UP if re.search(r'"Reference" "([^"]*)"', block)[1] in HOLES else d
    elif not d and (kind in ("segment", "via") or kind == "zone" and "teardrop" in block):  # USB, V_BUS and +5V tracks in no group
        d = UP if 0 < float(first[1]) - OX < 30 and 15 < float(first[2]) - OY < 41 else None
    if not d:
        return block
    point = r"\((at|start|end|mid|center|xy) (-?[\d.]+) (-?[\d.]+)"
    new = lambda p: f"({p[1]} {float(p[2]) + d[0]:.6f} {float(p[3]) + d[1]:.6f}"
    if kind != "footprint":
        return "".join(re.sub(point, new, part) if V_BUS_END not in part else part for part in re.split(r"(\(end [^)]*\))", block))
    # in a footprint, only the first place and the keep-out zones are on the board
    block = re.sub(point, new, block, count=1)
    return re.sub(r"\n\t\t\(zone\n[\s\S]*?\n\t\t\)", lambda z: re.sub(point, new, z[0]), block)


BOARD.write_text(items.sub(outline, items.sub(shift, s)))
