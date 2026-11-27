# Moves the four top-edge encoders into a quarter-turned 2x2 block in the centre of the board, each with its
# LED and diode over it: above the top row, below the bottom row. Everything that belongs to an encoder moves
# with it as one rigid piece: its six filter parts on the back and its own short tracks and vias. Each LED and
# diode pair moves as a second rigid piece with its tracks and vias, and ends up level (angle 0).
# A track that joins the two pieces cannot follow both, so it is deleted (two of them, on the right half).
# Close the PCB editor first. Expects the board as it was on 2026-11-27; a second run stops without writing.
import math
import re

BOARD = "/Users/jordanethomas/Documents/Projects/keyboards/slack/hardware/v1-electronics/slack.kicad_pcb"

X = 192.3245       # mm, the centre line
CENTRE_Y = 96.2    # mm, middle of the block (the bottom LED pairs then just clear the LED driver zones)
COLUMN = 13.2      # mm, centre line to an encoder's centre: 2.7 keeps the centre screw clear + 10.5 to the centre
ROW = 18.75        # mm, top row to bottom row
LED_GAP = 11.3     # mm, an encoder's centre to the middle of its LED and diode pair
PAIR_V = 13.4      # mm, where the pair sits today, measured down the encoder from its centre
SKIP_NETS = {"V_BUS"}   # a power track that only passes under H1-RE1 today; it stays where it is

# encoder: (side: -1 left / +1 right, row: 0 top / 1 bottom, its parts on the back, its LED and diode)
ENCODERS = {
    "H1-RE1": (-1, 0, ["C1", "C2", "R1", "R2", "R4", "R35"], ["H1-LED37", "H1-DRE1"]),
    "H1-RE2": (-1, 1, ["C5", "C6", "R9", "R10", "R12", "R26"], ["H1-LED38", "H1-DRE2"]),
    "H2-RE1": (+1, 0, ["C3", "C4", "R5", "R6", "R7", "R8"], ["H2-LED37", "H2-DRE1"]),
    "H2-RE2": (+1, 1, ["C7", "C8", "R13", "R14", "R15", "R16"], ["H2-LED38", "H2-DRE2"]),
}

NUM = r"-?[\d.]+"
AT = re.compile(rf"\(at ({NUM}) ({NUM})(?: ({NUM}))?\)")
POINT = re.compile(rf"\((start|end|at) ({NUM}) ({NUM})\)")
text = open(BOARD, encoding="utf-8", newline="").read()


def num(v):
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def to_local(pose, x, y):
    """A board point as seen from a pose (x, y, angle): u across it, v down it."""
    px, py, a = pose
    a = math.radians(a)
    return (x - px) * math.cos(a) - (y - py) * math.sin(a), (x - px) * math.sin(a) + (y - py) * math.cos(a)


def to_board(pose, u, v):
    px, py, a = pose
    a = math.radians(a)
    return px + u * math.cos(a) + v * math.sin(a), py - u * math.sin(a) + v * math.cos(a)


def carry(old, new, x, y):
    """Where a point ends up when the piece it rides on goes from pose old to pose new."""
    return to_board(new, *to_local(old, x, y))


def footprint_span(ref):
    name = f'(property "Reference" "{ref}"'
    assert text.count(name) == 1, ref
    a = text.rindex("\n\t(footprint ", 0, text.index(name))
    return a, text.index("\n\t)", a) + 3


def pose_of(ref):
    a, b = footprint_span(ref)
    m = AT.search(text, a, b)
    return float(m.group(1)), float(m.group(2)), float(m.group(3) or 0)


def move_footprint(ref, old, new):
    """Move a part and turn it. Its pads and texts store their angle already turned, so they turn too."""
    global text
    a, b = footprint_span(ref)
    turn = new[2] - old[2]
    first = [True]

    def fix(m):
        x, y, angle = float(m.group(1)), float(m.group(2)), float(m.group(3) or 0)
        if first[0]:                      # the part's own place
            first[0] = False
            x, y = carry(old, new, x, y)
        angle = 180 - (180 - angle - turn) % 360      # kept in KiCad's range, above -180 up to 180
        return f"(at {num(x)} {num(y)}" + (f" {num(angle)})" if angle else ")")

    text = text[:a] + AT.sub(fix, text[a:b]) + text[b:]


# ---- where everything is today, and where it goes
plan = []   # (old pose, new pose, parts, box in the old pose: u0, u1, v0, v1)
for ref, (side, row, back_parts, pair) in ENCODERS.items():
    old = pose_of(ref)
    assert old[1] < 45, f"{ref} is not on the top edge any more: already moved?"
    new = (X + side * COLUMN, CENTRE_Y + (row - 0.5) * ROW, 90 * side)
    plan.append((old, new, [ref] + back_parts, (-9.25, 9.25, -10.5, 11.7)))
    pair_old = to_board(old, 0, PAIR_V) + (old[2],)
    pair_new = (new[0], new[1] + (LED_GAP if row else -LED_GAP), 0)
    plan.append((pair_old, pair_new, pair, (-4.3, 4.3, 11.7 - PAIR_V, 15.6 - PAIR_V)))

# ---- tracks and vias: each one rides with the piece whose box holds all of its points
def rewrite_track(m):
    block = m.group(0)
    if re.search(r'\(net "([^"]*)"\)', block).group(1) in SKIP_NETS:
        return block
    points = [(float(p.group(2)), float(p.group(3))) for p in POINT.finditer(block)]
    homes = []
    for old, new, parts, (u0, u1, v0, v1) in plan:
        inside = [u0 <= u <= u1 and v0 <= v <= v1 for u, v in (to_local(old, *p) for p in points)]
        if all(inside):
            return POINT.sub(lambda p: "(%s %s %s)" % ((p.group(1),) + tuple(num(c) for c in carry(old, new, float(p.group(2)), float(p.group(3))))), block)
        homes.append(any(inside))
    if sum(homes) == 2 and block.count("Net-(H"):   # one end on an encoder, the other on its LED pair
        deleted.append(block)
        return ""
    return block


deleted = []
text = re.sub(r"\n\t\((?:segment|via)\n.*?\n\t\)", rewrite_track, text, flags=re.S)
for old, new, parts, box in plan:
    for ref in parts:
        move_footprint(ref, old, new)
    print(f"  ok  {parts[0]} and {len(parts) - 1} more -> ({num(new[0])}, {num(new[1])}) angle {num(new[2])}")
print(f"  ok  {len(deleted)} track(s) deleted because they joined an encoder to its LED pair")

open(BOARD, "w", encoding="utf-8", newline="").write(text)
print("Written.")
