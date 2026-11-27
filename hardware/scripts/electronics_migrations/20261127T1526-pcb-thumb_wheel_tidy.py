"""Tidy the thumb clusters after the wheel's LED and diode moved above the encoder.

 1. Wheel LED + diode: centred on the wheel's axle, both on one row, and the right half made a mirror of the
    left (the right diode's via had been left behind at the old spot, and stray track ends remained).
 2. The five thumb keys of each half move 0.25 mm away from the encoder, each one with its LED, diode, vias,
    tracks and keep-out areas.

Places are given in each encoder's own frame: x across (pin A at 0, the axle at 2.5), y along the axle
(the wheel is at +y, so "above the encoder" is -y).
Text edit of slack.kicad_pcb (KiCad 10.0), written back in place.

Run from anywhere:  python3 scripts/electronics_migrations/20261127T1526-pcb-thumb_wheel_tidy.py
"""
import math, pathlib, re, uuid

PCB = pathlib.Path(__file__).resolve().parents[2] / 'v1-electronics' / 'slack.kicad_pcb'

ROW = -7.55            # y of the wheel's LED and diode (both halves)
STEP = 0.25            # how far each thumb key moves away from the encoder
WHEEL = {              # encoder: LED and diode with their x, and which way the diode's via leans
    'H1-RE3': {'led': ('H1-LED27', 3.85), 'diode': ('H1-D27', 1.15), 'via_dx': -0.08},
    'H2-RE3': {'led': ('H2-LED28', 1.15), 'diode': ('H2-D28', 3.85), 'via_dx': +0.08},
}
KEYS = {               # encoder: thumb keys and the side they sit on (-1 = the -x side, +1 = the +x side)
    'H1-RE3': {'H1-SW25': -1, 'H1-SW26': -1, 'H1-SW28': +1, 'H1-SW29': +1, 'H1-SW30': +1},
    'H2-RE3': {'H2-SW25': -1, 'H2-SW26': -1, 'H2-SW27': -1, 'H2-SW29': +1, 'H2-SW30': +1},
}
LEFT_BEHIND_VIA = ('H2-RE3', 3.89, 22.353)     # the right diode's via, still at the old spot
STRAY_TRACK_END = ('H2-RE3', -0.808, -8.488)   # a track end past the right LED's via; the left has none

NUM = r'(-?[\d.]+)'


def fmt(v):
    v = round(v, 6)
    return '0' if v == 0 else f'{v:.6f}'.rstrip('0').rstrip('.')

def to_local(frame, x, y):                # board mm -> a footprint's own frame (KiCad: y down, + = counter-clockwise)
    fx, fy, fa = frame
    a = math.radians(fa)
    dx, dy = x - fx, y - fy
    return dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)

def to_board(frame, lx, ly):              # a footprint's own frame -> board mm
    fx, fy, fa = frame
    a = math.radians(fa)
    return fx + lx * math.cos(a) + ly * math.sin(a), fy + ly * math.cos(a) - lx * math.sin(a)

def kind(item):                           # 'footprint', 'segment', 'via', 'zone', ...
    return re.match(r'\((\w+)', item).group(1)

def place(item):                          # x, y, angle of a footprint
    m = re.search(rf'\(at {NUM} {NUM}(?: {NUM})?\)', item)
    return float(m.group(1)), float(m.group(2)), float(m.group(3) or 0)

def nets(item):
    return set(re.findall(r'\(net "([^"]*)"\)', item))

def points(item):                         # the board points of a track, via or zone
    if kind(item) == 'segment':
        return [(float(x), float(y)) for _, x, y in re.findall(rf'\((start|end) {NUM} {NUM}\)', item)]
    if kind(item) == 'via':
        return [place(item)[:2]]
    if kind(item) == 'zone':
        return [(float(x), float(y)) for x, y in re.findall(rf'\(xy {NUM} {NUM}\)', item)]
    return []

def block_end(text, start):               # index just past the bracket that closes the one at start
    depth, i = 0, start
    while True:
        c = text[i]
        if c == '(': depth += 1
        elif c == ')':
            depth -= 1
            if depth == 0: return i + 1
        elif c == '"':                    # skip quoted text
            i += 1
            while text[i] != '"':
                i += 2 if text[i] == '\\' else 1
        i += 1

def shifted(item, dx, dy):                # the same item, moved by (dx, dy) board mm
    move = lambda m: f'({m.group(1)} {fmt(float(m.group(2)) + dx)} {fmt(float(m.group(3)) + dy)}'
    if kind(item) == 'segment':
        return re.sub(rf'\((start|end) {NUM} {NUM}', move, item)
    if kind(item) == 'via':
        return re.sub(rf'\((at) {NUM} {NUM}', move, item, count=1)
    if kind(item) == 'zone':
        return re.sub(rf'\((xy) {NUM} {NUM}', move, item)
    # a footprint: its own (at ...), plus any keep-out inside it (those are stored in board mm)
    item = re.sub(rf'\((at) {NUM} {NUM}', move, item, count=1)
    start = item.find('\n\t\t(zone')
    while start != -1:
        end = block_end(item, start + 3)
        item = item[:start] + re.sub(rf'\((xy) {NUM} {NUM}', move, item[start:end]) + item[end:]
        start = item.find('\n\t\t(zone', end)
    return item

def near(item, x, y, reach):              # is any point of this track/via within reach of (x, y)?
    return any(math.hypot(px - x, py - y) <= reach for px, py in points(item))


text = PCB.read_text()
body = text.rstrip()[:-1].rstrip()                         # drop the file's final ")"
head, *items = re.split(r'\n\t(?=\()', body)               # KiCad starts every top-level item on "\n\t("
index = {re.search(r'\(property "Reference" "([^"]+)"', it).group(1): i
         for i, it in enumerate(items) if kind(it) == 'footprint'}
copper = [i for i, it in enumerate(items) if kind(it) in ('segment', 'via')]
sx, sy = to_board(place(items[index[STRAY_TRACK_END[0]]]), *STRAY_TRACK_END[1:])
delete = {i for i in copper if kind(items[i]) == 'segment' and near(items[i], sx, sy, 0.01)}

# 1. the wheel's LED and diode ------------------------------------------------------------------------------
for encoder, parts in WHEEL.items():
    frame = place(items[index[encoder]])

    led, led_x = parts['led']
    x, y, _ = place(items[index[led]])
    nx, ny = to_board(frame, led_x, ROW)
    led_nets = nets(items[index[led]])
    for i in [index[led]] + [i for i in copper if nets(items[i]) and nets(items[i]) <= led_nets and near(items[i], x, y, 4)]:
        items[i] = shifted(items[i], nx - x, ny - y)       # the LED with its vias and tracks
    print(f'{led}: moved {math.hypot(nx - x, ny - y):.3f} mm')

    diode, diode_x = parts['diode']
    x, y, _ = place(items[index[diode]])
    nx, ny = to_board(frame, diode_x, ROW)
    row = next(n for n in nets(items[index[diode]]) if 'Row' in n)
    mine = [i for i in copper if nets(items[i]) == {row} and near(items[i], x, y, 2)]
    delete |= {i for i in mine if kind(items[i]) == 'segment'}        # old track stub(s), redrawn below
    via = [i for i in mine if kind(items[i]) == 'via']
    if not via:                                                        # the one left behind at the old spot
        ox, oy = to_board(place(items[index[LEFT_BEHIND_VIA[0]]]), *LEFT_BEHIND_VIA[1:])
        via = [i for i in copper if kind(items[i]) == 'via' and nets(items[i]) == {row} and near(items[i], ox, oy, 0.05)]
    vx, vy = to_board(frame, diode_x + parts['via_dx'], ROW - 0.925)
    px, py = to_board(frame, diode_x, ROW - 0.7)                       # the diode's row pad
    ox, oy = points(items[via[0]])[0]
    items[via[0]] = shifted(items[via[0]], vx - ox, vy - oy)
    items[index[diode]] = shifted(items[index[diode]], nx - x, ny - y)
    items.append(f'(segment\n\t\t(start {fmt(px)} {fmt(py)})\n\t\t(end {fmt(vx)} {fmt(vy)})\n\t\t(width 0.2)\n'
                 f'\t\t(layer "F.Cu")\n\t\t(net "{row}")\n\t\t(uuid "{uuid.uuid4()}")\n\t)')
    print(f'{diode}: moved {math.hypot(nx - x, ny - y):.3f} mm, via moved {math.hypot(vx - ox, vy - oy):.3f} mm')

print(f'removed {len(delete)} old track piece(s)')

# 2. the thumb keys ------------------------------------------------------------------------------------------
movable = [i for i, it in enumerate(items) if kind(it) in ('footprint', 'segment', 'via', 'zone')]
for encoder, keys in KEYS.items():
    frame = place(items[index[encoder]])
    for key, side in keys.items():
        key_frame = place(items[index[key]])
        def inside(i):                                     # inside this key's 19 x 19 mm square?
            pts = [place(items[i])[:2]] if kind(items[i]) == 'footprint' else points(items[i])
            return bool(pts) and all(abs(c) <= 9.5 for p in pts for c in to_local(key_frame, *p))
        group = [i for i in movable if i not in delete and inside(i)]
        bx, by = to_board((0, 0, frame[2]), side * STEP, 0)            # 0.25 mm across the axle, in board mm
        for i in group:
            items[i] = shifted(items[i], bx, by)
        print(f'{key}: moved {STEP} mm with {len(group) - 1} attached item(s)')

items = [it for i, it in enumerate(items) if i not in delete]
PCB.write_text(head + ''.join('\n\t' + it for it in items) + '\n)\n')
print('wrote', PCB)
