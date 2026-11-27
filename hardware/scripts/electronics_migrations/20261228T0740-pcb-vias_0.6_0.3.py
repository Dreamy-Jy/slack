"""Make every via 0.6 mm wide with a 0.3 mm hole, and set the same minimum in the project settings and the rule file.
33 vias must move a little to keep the spacing rules; their tracks move with them. Close the project in KiCad first. Run once."""
import re, sys
from pathlib import Path

V1 = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "v1-electronics"

MOVE = {                                               # via now (x, y): move (dx, dy), mm
    # beside the diode tracks
    (158.776, 122.624): (0.020, 0), (162.097, 103.866): (0.020, 0), (165.386, 85.066): (0.020, 0),
    (219.263, 85.066): (-0.014, 0.014), (222.552, 103.866): (0, 0.020), (225.873, 122.624): (0, 0.020),
    (259.281, 76.801): (-0.017, 0.010), (273.874, 49.855): (-0.039, 0.010), (280.490, 87.376): (-0.039, 0.010),
    (303.419, 107.706): (-0.039, 0.010), (320.062, 92.391): (-0.039, 0.010), (338.823, 89.083): (-0.039, 0.010),
    (342.131, 107.844): (-0.039, 0.010),
    # under the two trackpoints
    (122.606, 112.667): (0, -0.800), (123.156, 113.577): (0.400, 0), (121.644, 111.787): (0.113, -0.065),
    (120.749, 114.675): (0.050, 0.087), (263.005, 111.787): (-0.113, -0.065), (261.483, 112.107): (-0.043, -0.025),
    (263.900, 114.675): (0.071, 0.071),
    # charger IC2 and USB
    (207.578, 52.474): (-0.173, -0.100), (207.578, 53.174): (-0.400, 0), (207.578, 53.874): (-0.386, 0.104),
    (208.206, 50.122): (0.043, -0.025), (208.206, 50.662): (0.048, 0.013), (209.359, 53.711): (0.049, -0.117),
    (210.894, 55.536): (0, 0.400), (211.595, 55.549): (0.049, 0.049), (212.915, 51.555): (-0.022, 0.006),
    (213.410, 52.050): (0.071, 0.071), (205.100, 29.856): (0, 0.050), (212.770, 22.330): (0.050, -0.087),
    (214.190, 21.833): (-0.050, 0)}

def swap(text, old, new, count=1):
    assert text.count(old) == count, old
    return text.replace(old, new)

# ---- board
pcb = V1 / "slack.kicad_pcb"
B = re.split(r"\n\t(?=\()", pcb.read_text())           # one string for each item on the board
net = lambda b: re.search(r'\(net "([^"]*)"', b)[1]
near = lambda x, y: next((k for k in MOVE if abs(k[0] - x) < 0.02 and abs(k[1] - y) < 0.02), None)
def shift(m):                                          # moves one "(at x y)", "(start x y)" or "(end x y)"
    x, y = float(m[2]), float(m[3])
    dx, dy = MOVE[near(x, y)]
    return f"({m[1]} {x + dx:.6f} {y + dy:.6f})"

grown, moved = 0, {}
for i, b in enumerate(B):
    if not b.startswith("(via"): continue
    if "(size 0.5)" in b:
        B[i] = swap(swap(b, "(size 0.5)", "(size 0.6)"), "(drill 0.2)", "(drill 0.3)"); grown += 1
    at = re.search(r"\((at) (\S+) (\S+)\)", b)
    if k := near(float(at[2]), float(at[3])):
        moved[k] = net(b); B[i] = B[i].replace(at[0], shift(at))
assert (grown, len(moved)) == (551, 33), (grown, len(moved))
for i, b in enumerate(B):
    if b.startswith("(segment"):
        ok = lambda m: moved.get(near(float(m[2]), float(m[3]))) == net(b)
        B[i] = re.sub(r"\((start|end) (\S+) (\S+)\)", lambda m: shift(m) if ok(m) else m[0], b)

# ---- project settings: default net class, list of via sizes, smallest via
pro = V1 / "slack.kicad_pro"
p = pro.read_text()
p = swap(p, '"via_diameter": 0.5,\n        "via_drill": 0.2', '"via_diameter": 0.6,\n        "via_drill": 0.3')
for d in ("0.3", "0.5"):
    p = swap(p, f'        {{\n          "diameter": {d},\n          "drill": 0.2\n        }},\n', "")
p = swap(p, '"min_through_hole_diameter": 0.2', '"min_through_hole_diameter": 0.3')
p = swap(p, '"min_via_diameter": 0.2', '"min_via_diameter": 0.6')

# ---- rule file: the via rule goes last, because the last rule that matches is the one KiCad uses
dru = V1 / "slack.kicad_dru"
r = dru.read_text()
rule = re.search(r'# PCBWay 4-layer standard block.*?\n\(rule "via hole and diameter".*?\n\n', r, re.S)[0]
r = swap(r, rule, "").rstrip() + "\n\n# ----------------------------------------------------------------- via size, last so that no rule replaces it\n"
r += swap(rule, "min 0.45mm", "min 0.6mm").rstrip() + "\n"

pcb.write_text("\n\t".join(B)); pro.write_text(p); dru.write_text(r)
