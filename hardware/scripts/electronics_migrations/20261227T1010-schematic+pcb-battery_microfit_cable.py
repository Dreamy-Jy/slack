"""Replace J2 (XT30PW-M) and TH1 (board thermistor) with a 4-wire soldered Micro-Fit cable. TH1 moves to the battery."""
import re, sys, uuid
from pathlib import Path

V1 = Path(__file__).resolve().parents[2] / "v1-electronics"
SYMBOLS = Path(sys.argv[1] if len(sys.argv) > 1 else "/Applications/KiCad/KiCad.app/Contents/SharedSupport/symbols")
NAME = "MicroFit_Cable_2x18AWG_2x24AWG"
BATT, NTC, GND = "/Power Train/BATT", "/Power Train/NCT1", "DGND"
X0, Y0 = 208.0, 58.0                       # pin 1 on the board
#        pin  x   net   pad   drill silk
WIRES = [(1,  0, BATT, 2.6,  1.6,  "+"),
         (2,  4, NTC,  1.85, 0.85, "T"),
         (3,  8, GND,  1.85, 0.85, "T"),
         (4, 12, GND,  2.6,  1.6,  "-")]
new = []                                   # ids of the new copper, for the power group

def uid(): return str(uuid.uuid4())
def cid(): new.append(uid()); return new[-1]
def blocks(t): return re.split(r"\n\t(?=\()", t)
def ref(b): m = re.search(r'"Reference" "([^"]+)"', b); return m and m[1]

# ---------- footprint ----------
def text(s, x, y, layer, size=1): return f'(fp_text user "{s}" (at {x} {y} 0) (layer "{layer}") (uuid "{uid()}") (effects (font (size {size} {size}) (thickness 0.15))))'
def rect(x1, y1, x2, y2, layer, w): return f'(fp_rect (start {x1} {y1}) (end {x2} {y2}) (stroke (width {w}) (type solid)) (fill no) (layer "{layer}") (uuid "{uid()}"))'
def shapes(on_board):
    out = [rect(-1.8, -1.8, 13.8, 1.8, f"{side}.CrtYd", 0.05) for side in "FB"]
    for n, x, net, pad, drill, mark in WIRES:
        link = f'(net "{net}") (pinfunction "Pin_{n}_{n}") (pintype "passive")' if on_board else ""
        shape = "roundrect" if n == 1 else "circle"
        ratio = "(roundrect_rratio 0.1)" if n == 1 else ""
        out += [f'(pad "{n}" thru_hole {shape} (at {x} 0) (size {pad} {pad}) (drill {drill}) (layers "*.Cu" "*.Mask") (remove_unused_layers no) {ratio} {link} (uuid "{uid()}"))',
                text(mark, x, 2.6, "F.SilkS", 1.2)]
    return "\n\t\t".join(out)
DESC = "4 wires soldered to the board; Molex Micro-Fit 43640-0401 on the cable"
def prop(k, v, x, y, layer, hide=""): return f'(property "{k}" "{v}" (at {x} {y} 0) (layer "{layer}") {hide} (uuid "{uid()}") (effects (font (size 1 1) (thickness 0.15))))'
def footprint(on_board, reference="REF**", value=NAME):
    return "\n\t\t".join([f'(footprint "{"Molex:" if on_board else ""}{NAME}"', '(layer "F.Cu")'] +
        ([f'(uuid "{uid()}")', f"(at {X0} {Y0})"] if on_board else ['(version 20260206) (generator "migration")']) +
        [f'(descr "{DESC}")', prop("Reference", reference, 6, -2.8, "F.SilkS"), prop("Value", value, 6, 4.5, "F.Fab"),
         prop("Datasheet", "", 0, 0, "F.Fab", "(hide yes)"), prop("Description", DESC, 0, 0, "F.Fab", "(hide yes)")] +
        [prop(k, "", 0, 0, "F.Fab", "(hide yes)") for k in (FIELDS if on_board else [])] +
        ([f'(path "{PATH}")', '(sheetname "/Power Train/")', '(sheetfile "power.kicad_sch")'] if on_board else []) +
        ["(attr through_hole exclude_from_pos_files)", shapes(on_board)]) + "\n\t)"
(V1 / "Molex").mkdir(exist_ok=True)
(V1 / "Molex" / f"{NAME}.kicad_mod").write_text(footprint(False))
table = V1 / "fp-lib-table"
table.write_text(table.read_text().rstrip().removesuffix(")") + '\t(lib (name "Molex") (type "KiCad") (uri "${KIPRJMOD}/Molex") (options "") (descr ""))\n)\n')

# ---------- schematic ----------
sch = V1 / "power.kicad_sch"; S = blocks(sch.read_text())
SHEET = "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
FONT = "(effects (font (size 1.27 1.27)) (justify left))"
def shift(b, dx, dy): return re.sub(r"\(at ([\d.]+) ([\d.]+)", lambda m: f"(at {float(m[1])+dx:g} {float(m[2])+dy:g}", b)
def put(b, key, x, y, side="left"):        # move one visible text of a symbol
    return re.sub(rf'(property "{key}" "[^"]*"\s*)\(at [^)]*\)(.*?)\(justify \w+\)', rf"\1(at {x} {y} 0)\2(justify {side})", b, count=1, flags=re.S)
def off_board(b): return b.replace("(on_board yes)", "(on_board no)").replace("(in_pos_files yes)", "(in_pos_files no)")
def symbol(lib, name, value, desc, x, y, pins, tx, ty, mirror=""):
    font = FONT.replace("left", "right") if mirror else FONT      # KiCad mirrors the text side too
    return off_board(f"""(symbol (lib_id "{lib}") (at {x} {y} 0) {mirror} (unit 1) (body_style 1) (exclude_from_sim no) (in_bom yes) (on_board yes) (in_pos_files yes) (dnp no) (uuid "{uid()}")
		(property "Reference" "{name}" (at {tx} {ty} 0) {font}) (property "Value" "{value}" (at {tx} {ty + 2.54} 0) {font})
		(property "Footprint" "" (at {x} {y} 0) (hide yes)) (property "Datasheet" "" (at {x} {y} 0) (hide yes)) (property "Description" "{desc}" (at {x} {y} 0) (hide yes))
		{" ".join(f'(pin "{p}" (uuid "{uid()}"))' for p in pins)} (instances (project "slack" (path "{SHEET}" (reference "{name}") (unit 1)))))""")
def wire(*p): return [f'(wire (pts (xy {a[0]} {a[1]}) (xy {b[0]} {b[1]})) (stroke (width 0) (type default)) (uuid "{uid()}"))' for a, b in zip(p, p[1:])]
def label(n, x, y): return f'(label "{n}" (at {x} {y} 180) (effects (font (size 1.27 1.27)) (justify right bottom)) (uuid "{uid()}"))'
def note(s, x, y, size=1.27, color=""): return f'(text "{s}" (exclude_from_sim no) (at {x} {y} 0) (effects (font (size {size} {size}) {color}) (justify left top)) (uuid "{uid()}"))'

def in_box(b):                             # the old wires, labels and dots of J2 and TH1
    p = re.search(r"\((?:xy|at) ([\d.]+) ([\d.]+)", b)
    x, y = float(p[1]), float(p[2])
    return 299 < x < 342 and 220 < y < 240 or (x, y) == (271.78, 251.46)
keep = []
for b in S:
    kind, name = b.split()[0], ref(b) if b.startswith("(symbol\n") else None
    if kind in ("(wire", "(label", "(junction") and in_box(b): continue
    if kind in ("(wire", "(junction") and "271.78 238.76" in b and ("241.3" in b or kind == "(junction"): continue
    if name in ("#PWR0157", "#PWR0119"): continue
    if name in ("C50", "#PWR0117"): b = shift(b, -15.24, 0)
    if name == "#PWR0116": b = shift(b, -15.24, 5.08)
    if name == "J2":
        PATH = "/a24a3d75-e466-4feb-b98a-50e4b7a182a1/" + re.search(r'\n\t\t\(uuid "([^"]+)"', b)[1]
        FIELDS = [k for k in re.findall(r'\(property "([^"]+)"', b) if k not in ("Reference", "Value", "Footprint", "Datasheet", "Description")]
        b = shift(b, -15.24, 2.54).replace("Connector_Generic_MountingPin:Conn_01x02_MountingPin", "Connector_Generic:Conn_01x04")
        b = b.replace('"XT30PW-M"', '"43640-0401"').replace("Amass:AMASS_XT30PW-M_1x02_P2.50mm_Horizontal_Tight", f"Molex:{NAME}")
        b = re.sub(r'("Description" )"[^"]*"', rf'\1"{DESC}"', b).replace("(in_pos_files yes)", "(in_pos_files no)")
        b = b.replace('(pin "MP"', '(pin "3"').replace("\n\t\t(instances", f'\n\t\t(pin "4"\n\t\t\t(uuid "{uid()}")\n\t\t)\n\t\t(instances')
        b = put(put(b, "Reference", 310.5, 217.17, "right"), "Value", 310.5, 219.71, "right")
    if name == "TH1":
        b = off_board(shift(b, 50.8, -15.24)).replace("Vishay Intertech:NTCLE413E2103F102L", "")
        b = b.replace("part selected: NTCLE413E2103F102L", "part selected: NTCLE433E3103F524A")
        b = put(put(b, "Reference", 326.39, 231.14, "right"), "Value", 326.39, 233.68, "right")
    if b.startswith('(text "Battery Connector"'): b = shift(b, -20.32, 0)
    if b.startswith('(text "Protected Cell'):
        b = re.sub(r"\\n\\nRethink.*?MR30PW-M\.", "", b); b = b.replace("(at 299.72 241.3 0)", "(at 292.1 250.19 0)")
    if b.startswith("(rectangle") and "256.54 205.74" in b: b = b.replace("342.9 266.7", "354.33 266.7")
    keep.append(b)
RED = "(color 200 60 0 1)"
keep[-1:-1] = [
    *wire((287.02, 226.06), (304.8, 226.06)), *wire((287.02, 223.52), (304.8, 223.52), (304.8, 226.06)), label("BATT", 287.02, 226.06), label("BATTSNS", 287.02, 223.52),
    *wire((302.26, 228.6), (304.8, 228.6)), label("NCT1", 302.26, 228.6), *wire((304.8, 231.14), (304.8, 233.68)),
    *[f'(junction (at {x} 226.06) (diameter 0) (color 0 0 0 0) (uuid "{uid()}"))' for x in (289.56, 304.8)],
    note("The sensor (TH1) is not here.\\nIt is on the battery and\\nconnects through J2 pin 2.", 259.08, 243.84, color=RED),
    # everything right of the plug is off the board
    f'(rectangle (start 311.15 210.82) (end 353.06 247.65) (stroke (width 0.5) (type dash) {RED}) (fill (type none)) (uuid "{uid()}"))',
    note("OFF BOARD: battery pack", 312.42, 212.09, 1.8, RED), note("TH1 is taped to the cell.\\nIts 2 wires go to the plug.", 319.5, 240.03, color=RED),
    symbol("Connector_Generic:Conn_01x04", "J4", "43645-0400", "Molex Micro-Fit socket on the battery cable, mates with J2", 312.42, 228.6, "1234", 312.42, 217.17, "(mirror y)"),
    symbol("Device:Battery_Cell", "BT1", "1S LiPo", "Battery cell, not chosen yet; must supply 3 A or more", 341.63, 231.14, "12", 344.4, 228.6),
    *wire((317.5, 226.06), (317.5, 222.25), (341.63, 222.25), (341.63, 226.06)), *wire((317.5, 233.68), (317.5, 237.49), (341.63, 237.49), (341.63, 233.68)),
    *wire((317.5, 228.6), (320.04, 228.6), (320.04, 226.06), (322.58, 226.06)), *wire((317.5, 231.14), (320.04, 231.14), (320.04, 233.68), (322.58, 233.68))]
t = "\n\t".join(keep)
def kicad_symbol(lib, name):
    s = (SYMBOLS / f"{lib}.kicad_sym").read_text()
    return re.search(rf'\n\t\(symbol "{name}".*?\n\t\)', s, re.S)[0].replace(f'"{name}"', f'"{lib}:{name}"', 1).replace("\n", "\n\t")
old = re.search(r'\n\t\t\(symbol "Connector_Generic_MountingPin:Conn_01x02_MountingPin".*?\n\t\t\)', t, re.S)[0]
t = t.replace(old, kicad_symbol("Connector_Generic", "Conn_01x04") + kicad_symbol("Device", "Battery_Cell"))
sch.write_text(t)

# ---------- board ----------
pcb = V1 / "slack.kicad_pcb"; B = blocks(pcb.read_text())
th1 = next(re.search(r'\n\t\t\(uuid "([^"]+)"', b)[1] for b in B if ref(b) == "TH1")
B = [b for b in B if not (b.startswith("(footprint") and ref(b) in ("J2", "TH1"))]
B = [b.replace("(end 222.4 54.405)", "(end 222.4 53.1)") for b in B]           # NCT1 pad: cut the part that reached TH1
def zone(net, pts, priority, pads):
    p = " ".join(f"(xy {x} {y})" for x, y in pts)
    return f'(zone (net "{net}") (layer "F.Cu") (uuid "{cid()}") (hatch edge 0.5) (priority {priority}) (connect_pads {pads} (clearance 0.2)) (min_thickness 0.2) (fill yes (thermal_gap 0.3) (thermal_bridge_width 1)) (polygon (pts {p})))'
def track(net, *pts): return [f'(segment (start {a[0]} {a[1]}) (end {b[0]} {b[1]}) (width 0.2) (layer "B.Cu") (net "{net}") (uuid "{cid()}"))' for a, b in zip(pts, pts[1:])]
def via(net, x, y): return f'(via (at {x} {y}) (size 0.6) (drill 0.3) (layers "F.Cu" "B.Cu") (net "{net}") (uuid "{cid()}"))'
copper = [zone(BATT, [(206, 51.8), (211.5, 51.8), (211.5, 53.1), (209.8, 53.1), (209.8, 59.6), (206, 59.6)], 20, "yes"),
          zone(GND, [(210.05, 53.3), (222.4, 53.3), (222.4, 60.8), (210.05, 60.8)], 10, ""),
          f'(segment (start 221.75 52.6) (end 221.75 54) (width 0.2) (layer "F.Cu") (net "{NTC}") (uuid "{cid()}"))', via(NTC, 221.75, 54),
          *track(NTC, (221.75, 54), (216, 54), (X0 + 4, Y0)),
          *track(BATT, (208.799997, 48.667161), (208.8, 57.2), (X0, Y0)),      # battery sense: measures at the wire
          *[via(GND, x, y) for x, y in [(212.3, 53.9), (213.3, 53.9), (212.3, 54.9), (218, 55.6), (219, 55.6), (220, 55.6)]]]
i = next(i for i, b in enumerate(B) if b.startswith("(group") and th1 in b)
j2 = footprint(True, "J2", "43640-0401")
new.append(re.search(r'\(uuid "([^"]+)"', j2)[1])            # J2 and its copper join the charger (IC2) group
B[i] = B[i].replace(f'"{th1}"', " ".join(f'"{n}"' for n in new))
k = next(i for i, b in enumerate(B) if b.startswith("(footprint"))
B[k:k] = [j2, *copper]
pcb.write_text("\n\t".join(B))
