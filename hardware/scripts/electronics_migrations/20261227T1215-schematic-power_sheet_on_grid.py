"""Put every symbol, pin, wire and dot of the power sheet on the 2.54 mm grid. Drawing only: no connection changes."""
import re
from pathlib import Path

V1 = Path(__file__).resolve().parents[2] / "v1-electronics"
SHEET, LIB = V1 / "power.kicad_sch", V1 / "Slack" / "Slack.kicad_sym"
FONT = "(effects (font (size 1.27 1.27)))"

# ---------- symbols: the plug halves meet at x = 0; pins 1-4 at 7.62, 2.54, -5.08, -10.16 ----------
PIN_Y = {1: 7.62, 2: 2.54, 3: -5.08, 4: -10.16}
def pin(n, name, x, y, angle, length): return f'(pin passive line (at {x} {y} {angle}) (length {length}) (name "{name}" {FONT}) (number "{n}" {FONT}))'
def box(x1, y1, x2, y2, fill): return f'(rectangle (start {x1} {y1}) (end {x2} {y2}) (stroke (width 0.254) (type default)) (fill (type {fill})))'
def line(*p): return f'(polyline (pts {" ".join(f"(xy {x} {y})" for x, y in p)}) (stroke (width 0.25) (type default)) (fill (type none)))'
BODIES = {
    "MicroFit_4P_Male": [box(-2.54, 8.89, 0, -11.43, "background")] + [box(-2.54, y + 0.25, -0.4, y - 0.25, "outline") for y in PIN_Y.values()]
        + [pin(n, f"Pin_{n}", -5.08, y, 0, 2.54) for n, y in PIN_Y.items()],
    "MicroFit_4P_Female": [box(0, 8.89, 2.54, -11.43, "background")] + [line((0.4, y + 0.6), (1.5, y + 0.6), (1.5, y - 0.6), (0.4, y - 0.6)) for y in PIN_Y.values()]
        + [line((1.5, y), (2.54, y)) for y in PIN_Y.values()] + [pin(n, f"Pin_{n}", 5.08, y, 180, 2.54) for n, y in PIN_Y.items()],
    "Battery_Cell_Long": [box(-2.286, 1.778, 2.286, 1.524, "outline"), box(-1.524, 1.016, 1.524, 0.508, "outline"), line((0.762, 3.048), (1.778, 3.048)), line((1.27, 3.556), (1.27, 2.54)),
        pin(1, "+", 0, 10.16, 270, 8.382), pin(2, "-", 0, -7.62, 90, 8.128)]}
def redraw(t):
    for name, body in BODIES.items():
        t = re.sub(rf'(\n\t*)\(symbol "{name}_1_1".*?\1\)', lambda m: f'{m[1]}(symbol "{name}_1_1" {" ".join(body)}{m[1]})', t, count=1, flags=re.S)
    return t
LIB.write_text(redraw(LIB.read_text()))

# ---------- sheet ----------
def ref(b): return re.search(r'"Reference" "([^"]+)"', b)[1]
def shift(b, dx, dy=0): return re.sub(r"\(at ([\d.]+) ([\d.]+)", lambda m: f"(at {float(m[1])+dx:g} {float(m[2])+dy:g}", b)
def text_at(b, x, y):
    for key, dy in ("Reference", 0), ("Value", 2.54):
        b = re.sub(rf'(property "{key}" "[^"]*"\s*)\(at [^ ]+ [^ ]+', rf"\g<1>(at {x} {y + dy:g}", b, count=1)
    return b
MOVE = {"C41": -1.27, "#PWR096": -1.27, "#PWR091": -1.27, "C54": -1.27, "#PWR062": -1.27, "C40": -1.27, "#PWR095": -1.27, "TH1": -2.54}
MAIN_X = {"361.95": "360.68", "369.57": "368.3", "306.07": "304.8", "313.69": "312.42"}
keep = []
for b in re.split(r"\n\t(?=\()", redraw(SHEET.read_text())):
    kind = b.split()[0]
    if kind == "(symbol":
        name = ref(b)
        if name in MOVE: b = shift(b, MOVE[name])
        if name == "J2": b = text_at(shift(b, 2.54, -1.27), 311.15, 214.63)
        if name == "J4": b = text_at(shift(b, 0, -1.27), 313.69, 214.63)
        if name == "BT1": b = text_at(shift(b, -3.81), 340.36, 228.6)
        if name == "R57": b = b.replace("(at 269.24 222.25 0)", "(at 269.24 222.25 180)", 1).replace("(justify left)", "(justify right)")      # pin 1 back on NCT1, as on the board
    if kind in ("(wire", "(junction"):
        pts = re.findall(r"\((?:xy|at) ([\d.]+) ([\d.]+)", b)
        if pts in ([("304.8", "220.98"), ("304.8", "222.25")], [("299.72", "238.76"), ("299.72", "237.49")]): continue
        def snap(m):
            x, y = m[2], m[3]
            if y in ("91.44", "96.52", "99.06"): x = MAIN_X.get(x, x)
            if float(x) > 256 and 205 < float(y) < 245:
                y = {"222.25": "220.98", "237.49": "238.76"}.get(y, y)
                x = {"304.8": "307.34", "322.58": "320.04", "341.63": "337.82"}.get(x, x)
            return f"({m[1]} {x} {'127' if y == '125.73' else y}"
        b = re.sub(r"\((xy|at) ([\d.]+) ([\d.]+)", snap, b)
    if kind == "(rectangle": b = b.replace("311.15 208.28", "312.42 208.28").replace("353.06 247.65", "350.52 248.92").replace("354.33 266.7", "353.06 266.7")
    if b.startswith('(text "OFF BOARD'): b = b.replace("(at 312.42 209.55", "(at 314.96 210.82")
    if b.startswith('(text "Protected Cell'): b = b.replace("(at 292.1 250.19", "(at 292.1 251.46")
    keep.append(b)
SHEET.write_text("\n\t".join(keep))
