"""Grid step 1: move 10 groups of the top area to a 0.5 mm grid.

The grid starts at the mirror line (x 192.3245) and the top edge (y 15.8595).
Each group moves as one block, with its copper and its graphics. No part moves inside its group.
- J1, U1 and SW84 move only left or right: the board edge sets their height.
- The USB pair between U1 and FL1 is in the group of the lights, but it moves with J1, because FL1 does too.
- Q1 goes to the second nearest grid point. The nearest one is too close to other copper.
- The 7 teardrops are in no group. Each one moves with the group that it touches.

Save the board and close KiCad first. Commit first: git is the undo.
Run from the repo: python3 hardware/scripts/electronics_migrations/20261229T2330-pcb-groups_to_half_mm_grid.py
"""
import pathlib
import re

BOARD = pathlib.Path(__file__).resolve().parents[2] / "v1-electronics" / "slack.kicad_pcb"
MOVES = {  # chip: group, mm to the right, mm down
    "J1": ("5e767115", 0.1245, 0),
    "D90": ("75645eb7", 0.1195, 0.1845),
    "U1": ("c3d723d9", 0.189, 0),
    "SW84": ("51f20fb3", 0.1945, 0),
    "J3": ("04743429", -0.0755, 0.2345),
    "IC3": ("c4d1bcf4", 0.1995, 0.0745),
    "IC4": ("93c79aed", -0.103, 0.107),
    "IC1": ("e312441d", -0.1606, 0.0516),
    "Q1": ("7105132d", 0.2796, 0.063),
    "IC2": ("ee6ec657", -0.0955, -0.097),
}
TEARDROPS = {  # first point: chip
    "180.981613 39.476244": "IC1", "194.930518 32.545461": "U1", "230.176446 28.2275": "IC4",
    "214.652734 49.591697": "IC2", "217.234731 42.669775": "IC2",
    "215.595001 42.129693": "IC2", "215.739398 39.645322": "IC2",
}
s = BOARD.read_text()
items = re.compile(r"\n\t\((\w+)[\s\S]*?\n\t\)(?=\n)")
owner = {}  # item: chip. J1, D90, SW84 and J3 are groups inside the group of U1, but each has its own move
for m in items.finditer(s):
    if m[1] == "group":
        own = re.search(r'\n\t\t\(uuid "([^"]+)"', m[0])[1]
        for chip, (group, *_) in MOVES.items():
            if own.startswith(group):
                owner.update(dict.fromkeys(re.findall(r'"([0-9a-f-]{36})"', m[0]), chip))
moved = 0
num = lambda v: f"{v:.6f}".rstrip("0").rstrip(".")


def edit(m):
    global moved
    kind, block = m[1], m[0]
    uuid = re.search(r'\n\t\t\(uuid "([^"]+)"', block)
    chip = owner.get(uuid[1]) if uuid else None
    if kind == "zone":
        chip = TEARDROPS.get(re.search(r"\(xy ([^)]+)\)", block)[1])
    if kind == "segment" and chip == "D90" and '"/MCU/USB.D' in block:
        chip = "J1"
    if kind == "group" or not chip:
        return block
    moved += 1
    dx, dy = MOVES[chip][1:]
    new = lambda p: f"({p[1]} {num(float(p[2]) + dx)} {num(float(p[3]) + dy)}"
    point = r"\((at|start|end|mid|center|xy) (-?[\d.]+) (-?[\d.]+)"
    if kind != "footprint":
        return re.sub(point, new, block)
    # in a footprint, only the first (at ...) and the keep-out zones are places on the board
    block = re.sub(point, new, block, count=1)
    return re.sub(r"\n\t\t\(zone\n[\s\S]*?\n\t\t\)", lambda z: re.sub(point, new, z[0]), block)


s = items.sub(edit, s)
BOARD.write_text(s)
print(moved, "items moved")
