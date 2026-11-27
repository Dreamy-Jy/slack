"""Power sheet redraw: one main power line, L1 and L2 on it, TH1 as part of R57's divider, matching Micro-Fit symbols.
Drawing only: no electrical connection changes. Chip pins move on their symbols, never their numbers."""
import re, uuid
from pathlib import Path

V1 = Path(__file__).resolve().parents[2] / "v1-electronics"
SHEET = V1 / "power.kicad_sch"
LINE = 96.52                               # y of the main power line: V_BUS > IC2 > SYS > Q1 > L2 > IC1 > +5V
RED, PURPLE = "(color 200 60 0 1)", "(color 140 40 170 1)"

def uid(): return str(uuid.uuid4())
def ref(b): return re.search(r'"Reference" "([^"]+)"', b)[1]
def move(b, dx, dy): return re.sub(r"\((at|xy|start|end) ([\d.]+) ([\d.]+)", lambda m: f"({m[1]} {float(m[2])+dx:g} {float(m[3])+dy:g}", b)
def wire(*p, width=0, color=""): return [f'(wire (pts (xy {a[0]} {a[1]}) (xy {b[0]} {b[1]})) (stroke (width {width}) (type default) {color}) (uuid "{uid()}"))' for a, b in zip(p, p[1:])]
def power(*p): return wire(*p, width=0.5)
def dots(*p): return [f'(junction (at {x} {y}) (diameter 0) (color 0 0 0 0) (uuid "{uid()}"))' for x, y in p]
def label(n, x, y, angle=0): return f'(label "{n}" (at {x} {y} {angle}) (effects (font (size 1.27 1.27)) (justify {"right" if angle else "left"} bottom)) (uuid "{uid()}"))'
def note(s, x, y, color="", size=1.27): return f'(text "{s}" (exclude_from_sim no) (at {x} {y} 0) (effects (font (size {size} {size}) {color}) (justify left top)) (uuid "{uid()}"))'
def place(b, x, y, angle, tx, ty, justify="(justify left)", mirror=False):
    """Put a symbol at x, y with its name at tx, ty and its value one line lower."""
    old = re.search(r"\(at ([\d.]+) ([\d.]+) \d+\)", b)
    b = move(b, x - float(old[1]), y - float(old[2]))
    b = re.sub(r"\(at [^)]*\)", f"(at {x} {y} {angle})", b, count=1)
    if not mirror: b = re.sub(r"\s*\(mirror \w\)", "", b, count=1)
    for key, dy in ("Reference", 0), ("Value", 2.54):
        b = re.sub(rf'(property "{key}" "[^"]*"\s*)\(at [^)]*\)(.*?\n\t\t\t\t\)).*?\n\t\t\t\)', rf"\1(at {tx} {ty + dy} {angle % 180})\2 {justify})", b, count=1, flags=re.S)
    return b

def in_battery_box(b):
    x, y = map(float, re.search(r"\((?:xy|at) ([\d.]+) ([\d.]+)", b).groups())
    return 260 < x < 345 and 210 < y < 245

# ---------- symbols ----------
def pin(n, name, x, y, angle, length): return f'(pin passive line (at {x} {y} {angle}) (length {length}) (name "{name}" (effects (font (size 1.27 1.27)))) (number "{n}" (effects (font (size 1.27 1.27)))))'
def lines(*p, w=0.25): return f'(polyline (pts {" ".join(f"(xy {x} {y})" for x, y in p)}) (stroke (width {w}) (type default)) (fill (type none)))'
def box(x1, y1, x2, y2, fill): return f'(rectangle (start {x1} {y1}) (end {x2} {y2}) (stroke (width 0.254) (type default)) (fill (type {fill})))'
def define(name, prefix, numbers, body):
    props = " ".join(f'(property "{k}" "{v}" (at 0 0 0) {h} (effects (font (size 1.27 1.27))))' for k, v, h in
                     [("Reference", prefix, ""), ("Value", name, ""), ("Footprint", "", "(hide yes)"), ("Datasheet", "", "(hide yes)"), ("Description", "", "(hide yes)")])
    return f'(symbol "{name}" (pin_numbers {numbers}) (pin_names (offset 1.016) (hide yes)) (exclude_from_sim no) (in_bom yes) (on_board yes) {props} (symbol "{name}_1_1" {" ".join(body)}))'
PIN_Y = {1: 7.62, 2: 3.81, 3: -3.81, 4: -7.62}      # same spacing as TH1 (2, 3) and BT1 (1, 4), so every wire is straight
male = [box(-1.27, 8.89, 1.27, -8.89, "background")] + [box(-1.27, y + 0.25, 0.9, y - 0.25, "outline") for y in PIN_Y.values()] + [pin(n, f"Pin_{n}", -5.08, y, 0, 3.81) for n, y in PIN_Y.items()]
female = [box(-1.27, 8.89, 1.27, -8.89, "background")] + [lines((-0.9, y + 0.6), (0.2, y + 0.6), (0.2, y - 0.6), (-0.9, y - 0.6)) for y in PIN_Y.values()] + [lines((0.2, y), (1.27, y)) for y in PIN_Y.values()] + [pin(n, f"Pin_{n}", 5.08, y, 180, 3.81) for n, y in PIN_Y.items()]
battery = [box(-2.286, 1.778, 2.286, 1.524, "outline"), box(-1.524, 1.016, 1.524, 0.508, "outline"), lines((0.762, 3.048), (1.778, 3.048)), lines((1.27, 3.556), (1.27, 2.54)),
           pin(1, "+", 0, 8.89, 270, 7.112), pin(2, "-", 0, -6.35, 90, 6.858)]
SYMBOLS = {"MicroFit_4P_Male": define("MicroFit_4P_Male", "J", "(hide no)", male), "MicroFit_4P_Female": define("MicroFit_4P_Female", "J", "(hide no)", female),
           "Battery_Cell_Long": define("Battery_Cell_Long", "BT", "(hide yes)", battery)}
(V1 / "Slack").mkdir(exist_ok=True)
(V1 / "Slack" / "Slack.kicad_sym").write_text("(kicad_symbol_lib (version 20251024) (generator \"migration\")\n\t" + "\n\t".join(SYMBOLS.values()) + "\n)\n")
table = V1 / "sym-lib-table"
table.write_text(table.read_text().rstrip().removesuffix(")") + '\t(lib (name "Slack") (type "KiCad") (uri "${KIPRJMOD}/Slack/Slack.kicad_sym") (options "") (descr ""))\n)\n')

# chip symbols: pin number -> new place. SYS and SW share the main line; BST sits above SW so its capacitor hangs straight between them.
IC2_PINS = {6: (7.62, 2.54), 4: (7.62, -2.54), 13: (7.62, -7.62), 14: (7.62, -12.7), 12: (7.62, -15.24), 3: (-12.7, 12.7), 8: (-2.54, 12.7), 15: (-7.62, 12.7), 16: (-5.08, 12.7), 22: (-17.78, 12.7)}
IC1_PINS = {8: (-5.08, -5.08), 4: (-5.08, -10.16), 9: (-5.08, -10.16), 7: (-5.08, -15.24), 5: (30.48, -10.16), 1: (30.48, -15.24), 2: (30.48, -20.32)}
def repin(t, chip, pins):
    a = re.search(rf'\(symbol "(?:[^":]*:)?{chip}"', t).start()
    end = re.compile(r"\n\t*\(symbol \"(?!" + chip + ")").search(t, a + 10)
    b = end.start() if end else len(t)
    def one(m):
        n = int(re.search(r'\(number "(\d+)"', m[0])[1])
        return re.sub(r"\(at \S+ \S+", "(at %g %g" % pins[n], m[0], count=1) if n in pins else m[0]
    return t[:a] + re.sub(r'\(pin \w+ \w+\s*\(at .*?\(number "\d+"', one, t[a:b], flags=re.S).replace("(start -22.86 2.54)", "(start -22.86 10.16)") + t[b:]
sheet = SHEET.read_text().replace("MWSA1004S-2R2MT", "MWSA1005S-2R2MT")      # L2: the part that was chosen and that the footprint fits
for chip, pins, lib in ("MP2721GRH-0000-Z", IC2_PINS, "Monolithic Power Systems"), ("TPS61288LRQQR", IC1_PINS, "Texas Instruments"):
    sheet = repin(sheet, chip, pins)
    f = V1 / lib / f"{chip}.kicad_sym"
    f.write_text(repin(f.read_text(), chip, pins))
for old, new in ("Connector_Generic:Conn_01x04", "MicroFit_4P_Male"), ("Device:Battery_Cell", "Battery_Cell_Long"):
    d = SYMBOLS[new].replace(f'"{new}"', f'"Slack:{new}"', 1) + ("\n\t\t" + SYMBOLS["MicroFit_4P_Female"].replace('"MicroFit_4P_Female"', '"Slack:MicroFit_4P_Female"', 1) if new == "MicroFit_4P_Male" else "")
    sheet = re.sub(rf'\(symbol "{old}".*?\n\t\t\)', lambda m: d, sheet, count=1, flags=re.S)
    sheet = sheet.replace(f'(lib_id "{old}")', f'(lib_id "Slack:{new}")')

# ---------- drawing ----------
parts = re.split(r"\n\t(?=\()", sheet)
keep = []
for b in parts:
    kind = b.split()[0]
    pts = [(float(x), float(y)) for x, y in re.findall(r"\((?:xy|at|start|end) ([\d.]+) ([\d.]+)", b)[:2]]
    x, y = pts[0] if pts else (0, 0)
    name = ref(b) if kind == "(symbol" else None
    drawn = kind in ("(wire", "(label", "(junction")

    # ---- battery box: redraw the board side and the sensor wires ----
    if drawn and in_battery_box(b): continue
    if b.startswith('(text "The sensor (TH1)') or b.startswith('(text "TH1 is taped'): continue
    if b.startswith('(text "Battery Connector"'): b = move(b, 5.08, -7.62)
    if b.startswith('(text "Battery Config"'): b = move(b, -20.32, 0)
    if b.startswith('(text "Battery Temp Sensor"'): b = move(b, 8.89, 19.05)
    if b.startswith('(text "OFF BOARD'): b = move(b, 0, -2.54)
    if kind == "(rectangle" and x == 311.15: b = b.replace("311.15 210.82", "311.15 208.28")
    if name == "J2":
        b = place(b, 309.88, 229.87, 0, 310.5, 213.36, "(justify right)").replace('"43640-0401"', '"MicroFit 4-pin male"')
        b = re.sub(r'(property "Description" )"[^"]*"', r'\1"part selected: Molex 43640-0401; its 4 wires are soldered to the board"', b)
    if name == "J4":
        b = place(b, 312.42, 229.87, 0, 312.42, 213.36).replace("MicroFit_4P_Male", "MicroFit_4P_Female").replace('"43645-0400"', '"MicroFit 4-pin female"')
        b = re.sub(r'(property "Description" )"[^"]*"', r'\1"part selected: Molex 43645-0400; on the battery cable, mates with J2"', b)
    if name == "C50": b = place(b, 262.89, 229.87, 0, 265.43, 229.2)
    if name == "#PWR0117": b = move(b, 262.89 - 289.56, 237.49 - 231.14)
    if name == "#PWR0116": b = move(b, 299.72 - 304.8, 237.49 - 233.68)
    if name == "R57": b = place(b, 279.4, 226.06, 270, 279.4, 228.8, "")
    if name == "#PWR0118":
        b = move(b, 1.27, 0)
        b = re.sub(r'(property "Value" "[^"]*"\s*)\(at [^)]*\)(.*?)\(justify \w+\)', r"\1(at 271.4 224.4 0)\2(justify right)", b, count=1, flags=re.S)

    # ---- the two "Regulator Config" boxes: their parts and notes go up to the main line ----
    if kind == "(rectangle" and (x, y) in ((218.44, 170.18), (358.14, 170.18)): continue
    if b.startswith('(text "Regulator Config"') or name in ("#PWR0107", "#PWR0109"): continue
    if drawn and 168 < y < 203 and (219 < x < 240 or 366 < x < 380): continue
    if b.startswith('(text "Redid my'): b = move(b, 30.48, -118.11)
    if b.startswith('(text "You should use'): b = move(b, -2.54, -158.75)
    if name == "L1": b = place(b, 293.37, 91.44, 270, 293.37, 86.36, "")
    if name == "C47": b = place(b, 281.94, 88.9, 180, 284.48, 87.6, "(justify right)")
    if name == "L2": b = place(b, 382.27, LINE, 270, 382.27, LINE - 5.08, "")
    if name == "C48": b = place(b, 393.7, 93.98, 180, 396.24, 92.6, "(justify right)")

    # ---- main line ----
    if pts and 55 < y < 166 and x < 505:
        if drawn and (x, y) in ((284.48, 96.52), (284.48, 99.06), (403.86, 91.44), (403.86, 99.06)) and kind == "(label": continue
        if drawn and y == 101.6 and 284 < x < 330 and pts[-1][1] == 101.6: continue           # old SYS line
        if drawn and 345 < x < 404 and 95 < y < 105: continue                                   # old boost input line
        if drawn and (x, y) in ((297.18, 96.52), (302.26, 101.6), (309.88, 104.14)): continue
        if kind == "(wire" and x < 252 and pts[1][0] == 251.46: b = b.replace("251.46", "238.76").replace("(xy 236.22", "(xy 223.52")
        elif kind == "(label" and (x, y) in ((284.48, 111.76), (284.48, 114.3)): b = move(b, -12.7, -10.16)   # BATT, BATTSNS
        elif 200 < x < 288:                                                                     # IC2 and all it carries
            b = move(b, -12.7, -7.62 if y < 84 else 0)
            if name == "IC2": b = re.sub(r"\(at 269\.24 (8\d\.\d+)", lambda m: f"(at 269.24 {float(m[1]) - 8.89:g}", b)
        elif kind == "(wire" and x == 182.88 and pts[1][0] == 236.22: b = b.replace("236.22", "223.52")
        elif kind == "(label" and x == 439.42: b = move(b, 0, 5.08 if y < 100 else 2.54)            # FB, COMP
        elif x > 438 and not name == "IC1": b = move(b, 0, 7.62)                                # output line and its capacitors
        elif name == "IC1": b = re.sub(r"\(at 434\.34 (8\d\.\d+)", lambda m: f"(at 434.34 {float(m[1]) - 2.54:g}", b)
        elif name == "C54" or name == "#PWR062": b = move(b, 3.81, -5.08)
        elif name in ("C40", "#PWR095"): b = move(b, 3.81, -5.08)
        elif name == "#PWR090": b = move(b, 12.7, -5.08)
        elif name in ("C41", "#PWR096"): b = move(b, -8.89, -5.08)
        elif name == "#PWR091": b = move(b, -13.97, -5.08)
        elif name in ("C42", "#PWR097"): b = move(b, -7.62, 0)
        elif 284 < x < 354: b = move(b, 0, -5.08)                                               # on/off switch box
    keep.append(b)

keep[-1:-1] = [
    # charger: SYS is the main line. On USB, power reaches it through SW and L1; on battery, through BATT and the chip.
    *power((271.78, LINE), (299.72, LINE)), *power((299.72, LINE), (306.07, LINE)), *power((306.07, LINE), (309.88, LINE)), *power((309.88, LINE), (313.69, LINE)), *power((313.69, LINE), (332.74, LINE)),
    *power((271.78, 91.44), (281.94, 91.44)), *power((281.94, 91.44), (290.83, 91.44)), *power((295.91, 91.44), (299.72, 91.44), (299.72, LINE)), label("SW_MP", 271.78, 91.44),
    *wire((271.78, 86.36), (281.94, 86.36)), label("BST_MP", 271.78, 86.36),
    *power((309.88, 91.44), (309.88, LINE)), *power((306.07, LINE), (306.07, 99.06)), *power((313.69, LINE), (313.69, 99.06)),
    *dots((281.94, 91.44), (299.72, LINE), (306.07, LINE), (309.88, LINE), (313.69, LINE)),
    # boost: all the power goes through L2 into SW. VIN only feeds the chip itself.
    *power((347.98, LINE), (361.95, LINE)), *power((361.95, LINE), (369.57, LINE)), *power((369.57, LINE), (375.92, LINE)), *power((375.92, LINE), (379.73, LINE)),
    *power((361.95, LINE), (361.95, 99.06)), *power((369.57, 91.44), (369.57, LINE)),
    *power((384.81, LINE), (393.7, LINE)), *power((393.7, LINE), (403.86, LINE)), label("SW_TPS", 386.08, LINE),
    *wire((393.7, 91.44), (403.86, 91.44)), label("BST_TPS", 403.86, 91.44, 180),
    *wire((375.92, LINE), (375.92, 101.6), (388.62, 101.6)), *wire((388.62, 101.6), (403.86, 101.6)), *wire((388.62, 101.6), (388.62, 104.14)),
    *dots((361.95, LINE), (369.57, LINE), (375.92, LINE), (393.7, LINE), (388.62, 101.6)),
    # battery box: four straight wires on the battery side
    *wire((317.5, 222.25), (341.63, 222.25)), *wire((317.5, 226.06), (322.58, 226.06), width=0.4, color=PURPLE), *wire((317.5, 233.68), (322.58, 233.68), width=0.4, color=PURPLE), *wire((317.5, 237.49), (341.63, 237.49)),
    # board side
    *wire((262.89, 222.25), (297.18, 222.25)), *wire((297.18, 222.25), (304.8, 222.25)), *wire((262.89, 222.25), (262.89, 227.33)), *wire((262.89, 232.41), (262.89, 237.49)), label("BATT", 264.16, 222.25),
    *wire((264.16, 218.44), (297.18, 218.44), (297.18, 222.25)), label("BATTSNS", 264.16, 218.44), *dots((297.18, 222.25)),
    *wire((304.8, 237.49), (299.72, 237.49)), *dots((299.72, 237.49)),
    # the divider: VRNTC > R57 > NCT1 > plug pin 2 > TH1 > plug pin 3 > ground, one colour from end to end
    *wire((273.05, 226.06), (275.59, 226.06), width=0.4, color=PURPLE), *wire((283.21, 226.06), (304.8, 226.06), width=0.4, color=PURPLE), label("NCT1", 288.29, 226.06),
    *wire((304.8, 233.68), (299.72, 233.68), (299.72, 237.49), width=0.4, color=PURPLE),
    note("VOLTAGE DIVIDER (purple)\\nR57: on the board\\nTH1: on the battery\\nIC2 reads the middle (NCT1)", 267.97, 236.86, PURPLE),
    note("TH1: second half of the divider,\\ntaped to the cell", 317.5, 241.3, PURPLE)]
SHEET.write_text("\n\t".join(keep))

# ---------- board: J2's name and description follow the schematic ----------
pcb = V1 / "slack.kicad_pcb"
t = pcb.read_text().replace("MWSA1004S-2R2MT", "MWSA1005S-2R2MT")
a = t.index('(footprint "Molex:MicroFit_Cable')
b = t.index("(pad ", a)
j2 = t[a:b].replace('(property "Value" "43640-0401"', '(property "Value" "MicroFit 4-pin male"')
j2 = re.sub(r'(property "Description" )"[^"]*"', r'\1"part selected: Molex 43640-0401; its 4 wires are soldered to the board"', j2)
pcb.write_text(t[:a] + j2 + t[b:])
