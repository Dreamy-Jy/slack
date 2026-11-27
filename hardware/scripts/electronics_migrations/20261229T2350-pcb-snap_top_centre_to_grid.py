"""Grid step 2: put the top centre on the grid again.

1. Set KiCad's grid origin: mirror line x 192.3245, y 15.8595.
2. Move the power row (groups of IC1, Q1 and IC2, with all their copper) as one block to 0.5 mm.
3. Snap 30 small parts to 0.1 mm from their main chip, 0.09 mm at most.
   Their tracks stay: each track end stays inside its pad.

Save the board and close KiCad first. Commit first: git is the undo. Run it one time only.
"""
import pathlib
import re

BOARD = pathlib.Path(__file__).resolve().parents[2] / "v1-electronics" / "slack.kicad_pcb"
ROW = "e312441d", "7105132d", "ee6ec657"  # groups of IC1, Q1, IC2
DX, DY = -0.1955, -0.2205
TEARDROPS = "174.016513", "207.752734", "210.334731", "208.695001", "208.839398"  # in no group: first x
PARTS = {  # chip: its small parts
    "IC3": "C21 C22 C23 C24 C25 C34 C35 C36 R41 R42 R43",
    "IC4": "C26 C27 C28 C29 C30 C31 C32 C33 R45 R46",
    "U1": "C51 C52 C53 R58 R59 SW83",
    "D90": "R52 R53",
    "Q1": "R48",
}
OUTWARD = "C32 C34 R41 R45".split()  # the nearest place is too close to other copper or parts
s = BOARD.read_text()

# 1. grid origin
s = s.replace("\n\t(setup\n", "\n\t(setup\n\t\t(grid_origin 192.3245 15.8595)\n", 1)

# 2. power row
items = re.compile(r"\n\t\((\w+)[\s\S]*?\n\t\)(?=\n)")
row = set()
for m in items.finditer(s):
    if m[1] == "group" and re.search(r'\n\t\t\(uuid "([^"]+)"', m[0])[1].startswith(ROW):
        row.update(re.findall(r'"([0-9a-f-]{36})"', m[0]))


def move(m):
    block = m[0]
    uuid = re.search(r'\n\t\t\(uuid "([^"]+)"', block)
    teardrop = m[1] == "zone" and re.search(r"\(xy (\S+)", block)[1] in TEARDROPS
    if m[1] == "group" or not (teardrop or uuid and uuid[1] in row):
        return block
    point = r"\((at|start|end|mid|center|xy) (-?[\d.]+) (-?[\d.]+)"
    new = lambda p: f"({p[1]} {float(p[2]) + DX:.6f} {float(p[3]) + DY:.6f}"
    return re.sub(point, new, block, count=m[1] == "footprint")  # in a footprint, only the first is on the board


s = items.sub(move, s)


# 3. small parts
def snap(offset, ref):
    """Offset from the chip, on 0.1 mm."""
    push = 0.04 if ref in OUTWARD else 0
    return round(round(offset + (push if offset > 0 else -push), 4), 1)


def place(ref):
    """The (at x y) of a part: the match, x and y."""
    name = s.index(f'(property "Reference" "{ref}"')
    m = re.compile(r"\n\t\t\(at (\S+) ([^\s)]+)").search(s, s.rindex("\n\t(footprint ", 0, name))
    return m, float(m[1]), float(m[2])


for chip, refs in PARTS.items():
    _, cx, cy = place(chip)
    for ref in refs.split():
        m, x, y = place(ref)
        nx, ny = cx + snap(x - cx, ref), cy + snap(y - cy, ref)
        s = f"{s[:m.start()]}\n\t\t(at {nx:.4f} {ny:.4f}{s[m.end():]}"
BOARD.write_text(s)
