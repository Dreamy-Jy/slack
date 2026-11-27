"""Shorten the two bottom "spikes" of the board outline (under the thumb wheels) and move their mounting holes up.
The spikes used to wrap the long scroll caps; the caps are short now.

  UP   = how far each mounting hole and its spike's tip move toward the wheel, measured from where they
         were before this script first ran (hole 29.9 mm and tip 33.1 mm from the encoder's pin row)
  FLAT = width of the flat at the spike's tip (it was 8.2 mm)

A spike is:  bottom edge - fillet - 45 degree side - corner - flat - corner - 45 degree side - fillet - bottom edge.
The right spike is built in the right encoder's own frame (x across, y along the axle toward the wheel);
the left spike and hole are its mirror image.
Run it again with other numbers whenever you like: it always rebuilds the spikes from the four big
bottom-edge arcs, which it never changes.
Text edit of slack.kicad_pcb (KiCad 10.0), written back in place.

Run from anywhere:  python3 scripts/electronics_migrations/20261127T1526-pcb-thumb_spikes.py
"""
import math, pathlib, re

PCB = pathlib.Path(__file__).resolve().parents[2] / 'v1-electronics' / 'slack.kicad_pcb'

UP = 4.0
FLAT = 4.0

HOLE = (2.459, 29.9)       # right mounting hole (H12) before the move, in the right encoder's frame
TIP = 33.101               # y of the spike's flat before the move
CORNER = 6.224             # radius of the two corners at the tip (unchanged)
FILLET = 6.02              # radius of the fillets where the spike meets the bottom edge (unchanged)
MIRROR_X = 192.324133      # the board's centre line (x of H13 and H14)

NUM = r'(-?[\d.]+)'


def circle(start, mid, end):              # centre and radius of the circle through three points
    (x1, y1), (x2, y2), (x3, y3) = start, mid, end
    d = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    cx = ((x1 * x1 + y1 * y1) * (y2 - y3) + (x2 * x2 + y2 * y2) * (y3 - y1) + (x3 * x3 + y3 * y3) * (y1 - y2)) / d
    cy = ((x1 * x1 + y1 * y1) * (x3 - x2) + (x2 * x2 + y2 * y2) * (x1 - x3) + (x3 * x3 + y3 * y3) * (x2 - x1)) / d
    return (cx, cy), math.hypot(x1 - cx, y1 - cy)

def arc(centre, radius, start, end):      # an arc as KiCad stores it: start, a point half way, end
    mx, my = (start[0] + end[0]) / 2 - centre[0], (start[1] + end[1]) / 2 - centre[1]
    m = math.hypot(mx, my)
    return [start, (centre[0] + mx / m * radius, centre[1] + my / m * radius), end]

def place(item):                          # x, y, angle of a footprint
    m = re.search(rf'\(at {NUM} {NUM}(?: {NUM})?\)', item)
    return float(m.group(1)), float(m.group(2)), float(m.group(3) or 0)

def to_local(frame, x, y):                # board mm -> a footprint's own frame (KiCad: y down, + = counter-clockwise)
    a = math.radians(frame[2])
    dx, dy = x - frame[0], y - frame[1]
    return dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)

def to_board(frame, lx, ly):              # a footprint's own frame -> board mm
    a = math.radians(frame[2])
    return frame[0] + lx * math.cos(a) + ly * math.sin(a), frame[1] + ly * math.cos(a) - lx * math.sin(a)

def mirror(p):
    return 2 * MIRROR_X - p[0], p[1]

def half_spike(side, edge_centre, edge_radius):
    """One side of the spike, in the encoder's frame: side +1 = the +x side, -1 = the -x side.
    Returns the fillet and the corner as arcs running from the bottom edge toward the flat."""
    tip = TIP - UP
    corner_centre = (HOLE[0] + side * FLAT / 2, tip - CORNER)
    out = (side * math.sqrt(0.5), math.sqrt(0.5))           # points away from the spike, square to its side
    along = (side * math.sqrt(0.5), -math.sqrt(0.5))        # runs up the 45 degree side, away from the tip
    side_start = (corner_centre[0] + CORNER * out[0], corner_centre[1] + CORNER * out[1])
    # The fillet's centre sits FILLET away from the side and (edge_radius - FILLET) from the bottom edge's centre:
    # walk up the side by s until that is true (a quadratic in s).
    bx, by = side_start[0] + FILLET * out[0], side_start[1] + FILLET * out[1]
    ox, oy = bx - edge_centre[0], by - edge_centre[1]
    b, c = 2 * (ox * along[0] + oy * along[1]), ox * ox + oy * oy - (edge_radius - FILLET) ** 2
    s = (-b + math.sqrt(b * b - 4 * c)) / 2
    assert s >= 0, 'UP is too large for these corner and fillet sizes: the 45 degree side would vanish'
    fillet_centre = (bx + s * along[0], by + s * along[1])
    side_end = (fillet_centre[0] - FILLET * out[0], fillet_centre[1] - FILLET * out[1])
    m = math.hypot(fillet_centre[0] - edge_centre[0], fillet_centre[1] - edge_centre[1])
    on_edge = (edge_centre[0] + (fillet_centre[0] - edge_centre[0]) / m * edge_radius,
               edge_centre[1] + (fillet_centre[1] - edge_centre[1]) / m * edge_radius)
    return (arc(fillet_centre, FILLET, on_edge, side_end),
            arc(corner_centre, CORNER, side_start, (corner_centre[0], tip)))


text = PCB.read_text()
body = text.rstrip()[:-1].rstrip()                         # drop the file's final ")"
head, *items = re.split(r'\n\t(?=\()', body)               # KiCad starts every top-level item on "\n\t("
ref = lambda it: re.search(r'\(property "Reference" "([^"]+)"', it)
index = {ref(it).group(1): i for i, it in enumerate(items) if it.startswith('(footprint') and ref(it)}
frame = place(items[index['H2-RE3']])

# the outline: one polygon on Edge.Cuts whose corners are all arcs
edge = next(i for i, it in enumerate(items) if it.startswith('(gr_poly') and '(layer "Edge.Cuts")' in it)
arcs = [[(float(v[0]), float(v[1])), (float(v[2]), float(v[3])), (float(v[4]), float(v[5]))] for v in
        re.findall(rf'\(arc\s*\(start {NUM} {NUM}\)\s*\(mid {NUM} {NUM}\)\s*\(end {NUM} {NUM}\)\s*\)', items[edge])]
big = [i for i, a in enumerate(arcs) if circle(*a)[1] > 300]          # the four bottom-edge arcs
assert len(big) == 4, 'expected four big bottom-edge arcs'
r_outer, r_inner, l_inner, l_outer = big                   # in drawing order: right side first, then left

def local_circle(a):
    centre, radius = circle(*a)
    return to_local(frame, *centre), radius

# right spike, in the encoder's frame, in drawing order (from the +x side to the -x side)
c_out, rad_out = local_circle(arcs[r_outer])
c_in, rad_in = local_circle(arcs[r_inner])
fillet_a, corner_a = half_spike(+1, c_out, rad_out)
fillet_b, corner_b = half_spike(-1, c_in, rad_in)
edge_a = arc(c_out, rad_out, to_local(frame, *arcs[r_outer][0]), fillet_a[0])
edge_b = arc(c_in, rad_in, fillet_b[0], to_local(frame, *arcs[r_inner][2]))
right = [edge_a, fillet_a, corner_a, corner_b[::-1], fillet_b[::-1], edge_b]
right = [[to_board(frame, *p) for p in a] for a in right]
left = [[mirror(p) for p in a[::-1]] for a in right[::-1]]
left[0][0], left[-1][2] = arcs[l_inner][0], arcs[l_outer][2]          # keep the left edge's own end points
arcs = arcs[:r_outer] + right + arcs[r_inner + 1:l_inner] + left + arcs[l_outer + 1:]

pts = '\n\t\t\t'.join(f'(arc\n\t\t\t\t(start {a[0][0]:.6f} {a[0][1]:.6f})\n\t\t\t\t(mid {a[1][0]:.6f} {a[1][1]:.6f})'
                      f'\n\t\t\t\t(end {a[2][0]:.6f} {a[2][1]:.6f})\n\t\t\t)' for a in arcs)
start = items[edge].index('(pts')
items[edge] = items[edge][:start] + '(pts\n\t\t\t' + pts + '\n\t\t)' + items[edge][items[edge].index('\n\t\t(stroke'):]

# the two mounting holes
h12 = to_board(frame, HOLE[0], HOLE[1] - UP)
for hole, (x, y) in (('H12', h12), ('H11', mirror(h12))):
    items[index[hole]] = re.sub(rf'\(at {NUM} {NUM}', f'(at {x:.6f} {y:.6f}', items[index[hole]], count=1)
    print(f'{hole} -> ({x:.3f}, {y:.3f})')

PCB.write_text(head + ''.join('\n\t' + it for it in items) + '\n)\n')
print(f'spikes rebuilt: hole and tip {UP} mm up, flat {FLAT} mm wide, outline now {len(arcs)} arcs')
print('wrote', PCB)
