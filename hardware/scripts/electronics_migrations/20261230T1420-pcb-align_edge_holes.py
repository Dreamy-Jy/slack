"""Move 8 edge screw holes onto the middle line of their board corner, 3.2 mm from the edge (as H11 and H12).

Also deletes the group "Ground ring", because the ring joints must follow the holes.
Save and close KiCad, commit, run this once, then run 20261230T1330-pcb-ground_ring.py again.
"""
import re
from pathlib import Path

BOARD = Path(__file__).parents[2] / "v1-electronics" / "slack.kicad_pcb"
OX, OY = 192.3245, 15.8595  # start point of the grid; places are in mm from here
PLACES = {("H1", "H2"): (78.37, 18.83), ("H3", "H4"): (150.74, 19.37), ("H5", "H6"): (166.06, 106.26), ("H9", "H10"): (124.48, 115.38)}
new = {name: (side * x, y) for pair, (x, y) in PLACES.items() for name, side in zip(pair, (-1, 1))}

s = BOARD.read_text()
item = re.compile(r"\n\t\((\w+)[\s\S]*?\n\t\)(?=\n)")
ring = next(m[0] for m in item.finditer(s) if m[0].startswith('\n\t(group "Ground ring"'))
ring_ids = set(re.findall(r'"([0-9a-f-]{36})"', ring))  # the group and its members


def edit(m):
    block = m[0]
    uid = re.search(r'\n\t\t\(uuid "([^"]+)"', block)
    if uid and uid[1] in ring_ids:
        return ""
    ref = m[1] == "footprint" and re.search(r'"Reference" "([^"]*)"', block)[1]
    if ref in new:
        x, y = new[ref]
        block = re.sub(r"\n\t\t\(at \S+ [^\s)]+", f"\n\t\t(at {x + OX:.4f} {y + OY:.4f}", block, count=1)
    return block


BOARD.write_text(item.sub(edit, s))
