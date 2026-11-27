# Turns the four centre encoders upright (signal legs A B C pointing down) and stacks each one's diode and LED
# vertically in the gap between the two columns, beside the centre line: diode above, LED below.
# Each encoder moves as one rigid piece with its six filter parts on the back and its own vias and tracks.
# Each LED and diode pair moves as a second rigid piece with its vias and tracks. Row heights stay as they are.
# Close the PCB editor first. Expects the board as saved on 2026-11-27 at 10:38; a second run stops without writing.
import math
import re

BOARD = "/Users/jordanethomas/Documents/Projects/keyboards/slack/hardware/v1-electronics/slack.kicad_pcb"

X = 192.3245        # mm, the centre line
PAIR_X = 2.125      # mm, centre line to the middle of a diode and LED stack (leaves 0.65 between the two stacks)
ENCODER_X = 13.425  # mm, centre line to an encoder's centre (0.25 clear of its stack)

# encoder: (side: -1 left / +1 right, its parts on the back, its LED and diode)
ENCODERS = {
    "H1-RE1": (-1, ["C1", "C2", "R1", "R2", "R4", "R35"], ["H1-LED37", "H1-DRE1"]),
    "H1-RE2": (-1, ["C5", "C6", "R9", "R10", "R12", "R26"], ["H1-LED38", "H1-DRE2"]),
    "H2-RE1": (+1, ["C3", "C4", "R5", "R6", "R7", "R8"], ["H2-LED37", "H2-DRE1"]),
    "H2-RE2": (+1, ["C7", "C8", "R13", "R14", "R15", "R16"], ["H2-LED38", "H2-DRE2"]),
}
SHARED_NETS = {"DGND", "V_REG0", ""}   # tracks on these belong to the whole board, not to one encoder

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


def nets_of(ref):
    a, b = footprint_span(ref)
    return set(re.findall(r'\(net "([^"]*)"\)', text[a:b])) - SHARED_NETS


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


# ---- where each piece is today, and where it goes
plan = []   # (old pose, new pose, parts, box in the old pose: u0, u1, v0, v1, the piece's own nets)
for ref, (side, back_parts, pair) in ENCODERS.items():
    old = pose_of(ref)
    assert abs(old[2]) == 90, f"{ref} is not quarter-turned any more: already done?"
    new = (X + side * ENCODER_X, old[1], 0)
    nets = set().union(*[nets_of(r) for r in [ref] + back_parts])
    plan.append((old, new, [ref] + back_parts, (-9.25, 9.25, -10.5, 11.7), nets))
    led, diode = pose_of(pair[0]), pose_of(pair[1])
    pair_old = ((led[0] + diode[0]) / 2, (led[1] + diode[1]) / 2, 0)     # midway between them, lying level
    pair_new = (X + side * PAIR_X, old[1], 90 * side)                    # stood on end, diode on top
    plan.append((pair_old, pair_new, pair, (-4.4, 4.4, -2.4, 2.4), nets_of(pair[0]) | nets_of(pair[1])))


# ---- vias and tracks: each one rides with the piece that owns its net and whose box holds all of its points
def rewrite_track(m):
    block = m.group(0)
    net = re.search(r'\(net "([^"]*)"\)', block).group(1)
    points = [(float(p.group(2)), float(p.group(3))) for p in POINT.finditer(block)]
    for old, new, parts, (u0, u1, v0, v1), nets in plan:
        if net in nets and all(u0 <= u <= u1 and v0 <= v <= v1 for u, v in (to_local(old, *p) for p in points)):
            moved.append(net)
            return POINT.sub(lambda p: "(%s %s %s)" % ((p.group(1),) + tuple(num(c) for c in carry(old, new, float(p.group(2)), float(p.group(3))))), block)
    return block


moved = []
text = re.sub(r"\n\t\((?:segment|via)\n.*?\n\t\)", rewrite_track, text, flags=re.S)
for old, new, parts, box, nets in plan:
    for ref in parts:
        move_footprint(ref, old, new)
    print(f"  ok  {parts[0]} and {len(parts) - 1} more -> ({num(new[0])}, {num(new[1])}) angle {num(new[2])}")
print(f"  ok  {len(moved)} vias and tracks moved with them")

open(BOARD, "w", encoding="utf-8", newline="").write(text)
print("Written.")
