"""Move the charger LEDs (D87, D90) and their resistors (R53, R52) beside the USB plug J1.
The resistors change from 01005 to 0402, the size of the selected part. Run once. Git is the undo."""
import re, sys, uuid
from pathlib import Path

V1 = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "v1-electronics"
OLD, NEW = "Resistor_SMD:R_01005_0402Metric", "Resistor_SMD:R_0402_1005Metric"
PG, STAT = "/Power Train/PG{slash}NTC2", "/Power Train/STAT{slash}IB"
Y = 18.4                                             # centre line of the LEDs, 2.5 mm from the board edge
#        LED    x      resistor signal
PAIRS = [("D87", 220.9, "R53", PG),
         ("D90", 224.9, "R52", STAT)]

pcb, sch = V1 / "slack.kicad_pcb", V1 / "power.kicad_sch"
B = re.split(r"\n\t(?=\()", pcb.read_text())         # one string for each item on the board
uid = lambda: str(uuid.uuid4())
id_of = lambda b: re.search(r'\(uuid "([^"]+)"', b)[1]
def find(ref): return next(i for i, b in enumerate(B) if b.startswith("(footprint") and f'"Reference" "{ref}"' in b)

def angle(b): return float(re.search(r"\n\t\t\(at \S+ \S+?(?: (\S+))?\)", b)[1] or 0)
def place(b, x, y, turn):                            # KiCad stores the angle of each pad and text too
    old = angle(b)
    b = re.sub(r"(\n\t\t\t\(at \S+ \S+?)(?: ([-\d.]+))?\)", lambda m: f"{m[1]} {(float(m[2] or 0) - old + turn) % 360:g})", b)
    return re.sub(r"\n\t\t\(at [^)]*\)", f"\n\t\t(at {x:.4f} {y:.4f} {turn:g})", b, count=1)

def to_0402(b, led_net):                             # keep the fields of the resistor, take the pads from R58
    good = B[find("R58")]
    pads = place(good, 0, 0, angle(b)).split("(attr smd)")[1]
    pads = pads.replace("V_REG0", led_net).replace("/LED Matricies/I2C1.SDA", "VCC")
    pads = re.sub(r'\(uuid "[^"]+"\)', lambda _: f'(uuid "{uid()}")', pads)
    for key in ("descr", "tags"):
        b = re.sub(rf'\({key} "[^"]*"\)', re.search(rf'\({key} "[^"]*"\)', good)[0], b, count=1)
    return b.split("(attr smd)")[0].replace(OLD, NEW) + "(attr smd)" + pads

# 1. remove the old copper of the two LEDs
def is_old(b):
    if not b.startswith(("(segment", "(via")): return False
    y = float(re.search(r"\((?:start|at) \S+ ([\d.]+)", b)[1])
    return any(f'"Net-({d}-A)"' in b for d in ("D87", "D90")) or (y < 30 and any(f'"{n}"' in b for n in (PG, STAT)))
gone = [id_of(b) for b in B if is_old(b)]
B = [b for b in B if not is_old(b)]

# 2. place the parts
for led, x, res, _ in PAIRS:
    i, j = find(led), find(res)
    B[i] = place(B[i], x, Y, 0)
    B[j] = place(to_0402(B[j], f"Net-({led}-A)"), x + 0.9375, Y + 2.2, 270)
    B[j] = re.sub(r'("Reference" "R5\d"\s*)\(at [^)]*\)', r"\1(at 2.1 0 0)", B[j])
    gone.append(id_of(B[j]))                         # it leaves the charger group

# 3. short traces and vias; the three long traces are not routed
new = []
def track(net, x1, y1, x2, y2): new.append(f'(segment\n\t\t(start {x1:.4f} {y1:.4f})\n\t\t(end {x2:.4f} {y2:.4f})\n\t\t(width 0.2)\n\t\t(layer "F.Cu")\n\t\t(net "{net}")\n\t\t(uuid "{uid()}")\n\t)')
def via(net, x, y): new.append(f'(via\n\t\t(at {x:.4f} {y:.4f})\n\t\t(size 0.6)\n\t\t(drill 0.3)\n\t\t(layers "F.Cu" "B.Cu")\n\t\t(net "{net}")\n\t\t(uuid "{uid()}")\n\t)')
for led, x, _, signal in PAIRS:
    track(signal, x - 0.9375, Y, x - 0.9375, Y + 1.8); via(signal, x - 0.9375, Y + 1.8)
    track(f"Net-({led}-A)", x + 0.9375, Y, x + 0.9375, Y + 1.69)
x1, x2 = (x + 0.9375 for _, x, _, _ in PAIRS)
for a, b in ((x1, x2 - 1.875), (x2 - 1.875, x2)): track("VCC", a, Y + 2.71, b, Y + 2.71)
via("VCC", x2 - 1.875, Y + 2.71)

# 4. groups: out of the old group, into one of their own
B = [re.sub(r'\s*"(?:%s)"' % "|".join(gone), "", b) if b.startswith("(group") else b for b in B]
ids = sorted([id_of(B[find(r)]) for p in PAIRS for r in (p[0], p[2])] + [id_of(b) for b in new])
at = next(i for i, b in enumerate(B) if b.startswith("(segment"))
B[at:at] = new
g = next(i for i, b in enumerate(B) if b.startswith("(group"))
B.insert(g, '(group "Charger LEDs"\n\t\t(uuid "%s")\n\t\t(members %s)\n\t)' % (uid(), " ".join(f'"{i}"' for i in ids)))
pcb.write_text("\n\t".join(B))

# 5. schematic: the same footprint
text = sch.read_text()
text, n = re.subn(r'("Reference" "R5[23]".*?"Footprint" ")%s' % re.escape(OLD), rf"\g<1>{NEW}", text, flags=re.S)
assert n == 2 and OLD not in text
sch.write_text(text)
