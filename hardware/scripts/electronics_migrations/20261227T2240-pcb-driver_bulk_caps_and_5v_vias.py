"""LED drivers: move the 22 uF capacitors C21 and C26 beside PVCC pin 29, and add vias to the 5 V plane.
IC4 is IC3 turned by 180 degrees, so all places are given for IC3 only. Close the board in KiCad first. Run once."""
import re, sys, uuid
from pathlib import Path

V1 = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "v1-electronics"
pcb = V1 / "slack.kicad_pcb"
B = re.split(r"\n\t(?=\()", pcb.read_text())          # one string for each item on the board
def find(ref): return next(i for i, b in enumerate(B) if b.startswith("(footprint") and f'"Reference" "{ref}"' in b)

W, VIA = 0.6, 0.6                                     # trace width and via size, mm
PLUS = {"C22": (138.15, 38.40, -1, 0),                # + pad of the capacitor, and the direction of its two vias
        "C24": (146.85, 47.10, 0, 1),
        "C34": (153.67, 40.32, 1, 0),
        "C21": (149.70, 47.352, 0, 1)}
PIN20, PIN29 = (143.35, 38.40), (146.85, 41.90)       # on the trace between the pin and its 0.1 uF

def for_driver(turn):                                 # returns the new traces and vias of one driver
    at = (lambda x, y: (380 - x, 74.8 - y)) if turn else (lambda x, y: (x, y))
    out = []
    def track(a, b, w):
        (x1, y1), (x2, y2) = at(*a), at(*b)
        out.append(f'(segment\n\t\t(start {x1:.3f} {y1:.3f})\n\t\t(end {x2:.3f} {y2:.3f})\n\t\t(width {w})\n\t\t(layer "F.Cu")\n\t\t(net "+5V")\n\t\t(uuid "{uuid.uuid4()}")\n\t)')
    def via(p):
        x, y = at(*p)
        out.append(f'(via\n\t\t(at {x:.3f} {y:.3f})\n\t\t(size {VIA})\n\t\t(drill 0.3)\n\t\t(layers "F.Cu" "B.Cu")\n\t\t(net "+5V")\n\t\t(uuid "{uuid.uuid4()}")\n\t)')
    for x, y, dx, dy in PLUS.values():
        for s in (-0.45, 0.45):                       # two vias, 1.25 mm from the pad centre
            a = (x + s * abs(dy), y + s * abs(dx))
            b = (a[0] + 1.25 * dx, a[1] + 1.25 * dy)
            track(a, b, W); via(b)
    track((146.85, 47.1), (149.7, 47.1), 1.2)         # C24 + to C21 +
    via(PIN20)
    if turn: via(PIN29)                               # IC3 has this via already
    return out

def move(ref, x, y, turn):                            # half turn: + goes away from the chip, the name to the free side
    b = B[find(ref)]
    b = re.sub(r"\n\t\t\(at [^)]*\)", f"\n\t\t(at {x} {y} {turn})", b, count=1)
    b = re.sub(r"(\n\t\t\t\(at \S+ \S+?)(?: ([-\d.]+))?\)", lambda m: f"{m[1]} {(float(m[2] or 0) + 180) % 360:g})", b)
    B[find(ref)] = b.replace("(at 0 1.75 ", "(at 0 X ").replace("(at 0 -1.75 ", "(at 0 1.75 ").replace("(at 0 X ", "(at 0 -1.75 ")

new = []
for ref, x, y, turn in (("C21", 149.7, 46.0, 90), ("C26", 230.3, 28.8, -90)):
    move(ref, x, y, turn)
    items = for_driver(ref == "C26"); new += items
    ids = " ".join(re.search(r'\(uuid ("[^"]+")', b)[1] for b in items)
    cap = re.search(r'\(uuid ("[^"]+")', B[find(ref)])[1]
    g = next(i for i, b in enumerate(B) if b.startswith("(group") and cap in b)
    B[g] = B[g].replace(cap, f"{cap} {ids}")           # the new copper joins the group of its driver
for ref in ("C24", "C29"):                            # name to the free side, away from C21 and C26
    i = find(ref)
    B[i], n = re.subn(rf'("Reference" "{ref}"\s*\(at 0) -', r"\1 ", B[i])
    assert n == 1
k = next(i for i, b in enumerate(B) if b.startswith("(segment"))
B[k:k] = new
pcb.write_text("\n\t".join(B))
