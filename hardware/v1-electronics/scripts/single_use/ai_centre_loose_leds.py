# Places the four LEDs that belong to no key or switch as a square centred on the board's centre line:
# the two indicator LEDs on the left (H2-LED39, H1-LED39), the two charger status LEDs on the right (D87, D90).
# The spacing leaves room for the mock's via fan on each indicator LED (matrix_mock.py, led_pattern).
# The status LEDs' short tracks and vias move with them. Nobody's angle changes.
# Close the PCB editor first.  Undo: git restore slack.kicad_pcb (only if this is the one change since your last commit)
import re

BOARD = "/Users/jordanethomas/Documents/Projects/keyboards/slack/hardware/v1-electronics/slack.kicad_pcb"

X = 192.3245      # mm, the centre line (the MCU's x)
ROWS = [55.575, 60.125]              # mm, y of the top and bottom row: 4.55 mm apart, the mock's pitch for stacked RGBW LEDs
COLUMN_GAP = 4.6  # mm, indicator column centre to status column centre
LEFT = ["H2-LED39", "H1-LED39"]      # indicators, top to bottom
RIGHT = ["D87", "D90"]               # status LEDs, top to bottom
VIA = 1.9         # mm, a status LED's vias sit this far left and right of its centre
PAD = 0.9375      # mm, a status LED's pad centres sit this far left and right of its centre (0805 footprint)

# The LED outlines' outer edges sit the same distance from the centre line. A status LED's outline is 1.68 mm
# either side of its centre and an indicator's 0.9 mm, so both columns sit (1.68 - 0.9) / 2 = 0.39 mm left.
LEFT_X = X - COLUMN_GAP / 2 - 0.39
RIGHT_X = X + COLUMN_GAP / 2 - 0.39
PLACES = [(ref, LEFT_X, y) for ref, y in zip(LEFT, ROWS)] + [(ref, RIGHT_X, y) for ref, y in zip(RIGHT, ROWS)]

# Each status LED's vias and tracks, by the uuid KiCad gave them: (via, track)
STUBS = {
    "D87": {"left":  ("bb392132-4ea2-449d-95cc-caa5d4667505", "3891af3f-58f4-4c9f-9073-e8a133c2a8ba"),
            "right": ("2333cf2b-f7f4-4d98-b389-a70b93b8f8ea", "bdb3d2d2-7130-457d-987a-9e880ad9533a")},
    "D90": {"left":  ("65da0dd5-5f41-4e0f-b020-eea7851245be", "82882e4a-1800-4fbf-83c9-a8abaa8829e0"),
            "right": ("ebcfed6a-e089-4847-b0ce-3c3edb460a81", "2f512812-bc5c-431b-b8fa-7650d24255c6")},
}

text = open(BOARD, encoding="utf-8", newline="").read()


def num(v):
    return f"{v:.6f}".rstrip("0").rstrip(".")


def edit(uuid, pattern, new):
    """Replace one coordinate line inside the track or via with this uuid."""
    global text
    at = text.index(f'(uuid "{uuid}")')
    a, b = text.rindex("\n\t(", 0, at), text.index("\n\t)", at) + 3
    block, n = re.subn(pattern, new, text[a:b])
    assert n == 1, (uuid, pattern)
    text = text[:a] + block + text[b:]


def move_footprint(ref, x, y):
    """A footprint's own place is the first (at x y angle) line after its name; its pads follow it. The angle is kept."""
    global text
    name = f'(property "Reference" "{ref}"'
    assert text.count(name) == 1, ref
    a, b = text.rindex("\n\t(footprint ", 0, text.index(name)), text.index(name)
    block, n = re.subn(r"\n\t\t\(at [-\d.]+ [-\d.]+( [-\d.]+)?\)", lambda m: f"\n\t\t(at {num(x)} {num(y)}{m.group(1) or ''})", text[a:b])
    assert n == 1, ref
    text = text[:a] + block + text[b:]


for ref, x, y in PLACES:
    move_footprint(ref, x, y)
    for side, sign in (("left", -1), ("right", 1)) if ref in STUBS else ():
        via, track = STUBS[ref][side]
        edit(via, r"\(at [-\d.]+ [-\d.]+\)", f"(at {num(x + sign * VIA)} {num(y)})")
        edit(track, r"\(start [-\d.]+ [-\d.]+\)", f"(start {num(x + sign * VIA)} {num(y)})")
        edit(track, r"\(end [-\d.]+ [-\d.]+\)", f"(end {num(x + sign * PAD)} {num(y)})")
    print(f"  ok  {ref} -> ({num(x)}, {num(y)})")

open(BOARD, "w", encoding="utf-8", newline="").write(text)
print("Written.")
