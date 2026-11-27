"""Move the two thumb-wheel RC filters to the back of the board, under the wheel
(between the EC10E's pins and the click switch).  Same pattern as before, mirrored to the wheel side.
Text edit of slack.kicad_pcb (KiCad 10.0), written back in place.

Run from anywhere:  python3 scripts/electronics_migrations/20261127T1526-pcb-wheel_filters_under_wheel.py
"""
import math, pathlib, re

PCB = pathlib.Path(__file__).resolve().parents[2] / 'v1-electronics' / 'slack.kicad_pcb'

# part -> (x, y, angle) in its encoder's own frame: x across (pin A at 0, pin B at 2.5), y along the axle
# toward the wheel, angle added to the encoder's.  Rows: pull-up, series, cap.  Columns: channel A, channel B.
# Series resistors are turned so the pad on the encoder pin's net faces the pull-up.
PLACES = {
    'H1-RE3': {'R33': (0.25, 3.5, 0),    'R3':  (4.75, 3.5, 180),
               'R34': (0.25, 7.5, 90),   'R36': (4.75, 7.5, 90),
               'C17': (0.25, 11.0, 180), 'C18': (4.75, 11.0, 0)},
    'H2-RE3': {'R37': (0.25, 3.5, 0),    'R39': (4.75, 3.5, 180),
               'R38': (0.25, 7.5, 90),   'R40': (4.75, 7.5, 270),
               'C19': (0.25, 11.0, 180), 'C20': (4.75, 11.0, 0)},
}
AT = r'\(at (-?[\d.]+) (-?[\d.]+)(?: (-?[\d.]+))?\)'


def norm(deg):                            # angle into -180..180
    deg = (deg + 180.0) % 360.0 - 180.0
    return 180.0 if deg == -180.0 else deg

def fmt(v):
    v = round(v, 6)
    return '0' if v == 0 else f'{v:.6f}'.rstrip('0').rstrip('.')

def block(text, ref):                     # (start, end) of the footprint whose Reference is ref
    start = text.rfind('(footprint ', 0, text.index(f'(property "Reference" "{ref}"'))
    depth, i = 0, start
    while True:
        c = text[i]
        if c == '(': depth += 1
        elif c == ')':
            depth -= 1
            if depth == 0: return start, i + 1
        elif c == '"':                    # skip quoted text
            i += 1
            while text[i] != '"':
                i += 2 if text[i] == '\\' else 1
        i += 1

def place(text, ref):                     # x, y, angle of a footprint
    s, e = block(text, ref)
    m = re.search(AT, text[s:e])
    return float(m.group(1)), float(m.group(2)), float(m.group(3) or 0)

def move(text, ref, x, y, angle):
    s, e = block(text, ref)
    body = text[s:e]
    old = re.search(AT, body)
    turned = norm(angle - float(old.group(3) or 0))
    def turn(m):                          # pads and texts carry absolute angles, so they turn too
        parts = m.group(1).split()
        a = float(parts[2]) if len(parts) > 2 else 0.0
        return '(at %s %s %s%s)' % (parts[0], parts[1], fmt(norm(a + turned)), ''.join(' ' + p for p in parts[3:]))
    new = body[:old.start()] + '(at %s %s %s)' % (fmt(x), fmt(y), fmt(norm(angle))) + re.sub(r'\(at ([^)]*)\)', turn, body[old.end():])
    return text[:s] + new + text[e:]


text = PCB.read_text()
for encoder, parts in PLACES.items():
    ex, ey, ea = place(text, encoder)
    a = math.radians(ea)
    for ref, (lx, ly, la) in parts.items():
        bx = lx * math.cos(a) + ly * math.sin(a)          # KiCad rotation: y down, positive = counter-clockwise
        by = ly * math.cos(a) - lx * math.sin(a)
        text = move(text, ref, ex + bx, ey + by, la + ea)
        print(f'{encoder}: {ref} -> ({lx}, {ly}) from pin A')
PCB.write_text(text)
print('wrote', PCB)
